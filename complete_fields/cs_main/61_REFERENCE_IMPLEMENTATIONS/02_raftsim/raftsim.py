"""raftsim — an educational, synchronous Raft consensus simulation.

Simplifications vs real Raft: no real network/async, no persistent state,
no membership changes, elections triggered manually, AppendEntries is
synchronous. Still captures: terms, leader election with log-up-to-date
checks, log replication, majority commit, and follower catch-up.

API: Cluster(n) -> cluster; cluster.start_election(); cluster.propose(cmd).
Each node exposes role/term/log/commit_index/sm (applied state machine).
"""


class Node:
    def __init__(self, nid):
        self.id = nid
        self.term = 0
        self.voted_for = None
        self.role = "follower"
        self.leader_id = None
        self.log = []            # list of {"term":t, "index":i, "cmd":c}
        self.commit_index = 0    # index of highest committed entry (0 = none)
        self.sm = []             # applied commands (state machine)
        self.alive = True
        self.election_timeout = 0

    # --- helpers -----------------------------------------------------
    def last_log_term(self):
        return self.log[-1]["term"] if self.log else 0

    def last_log_index(self):
        return self.log[-1]["index"] if self.log else 0

    def up_to_date(self, other):
        """Is self's log at least as up-to-date as other's?"""
        lt, li = self.last_log_term(), self.last_log_index()
        ot, oi = other.last_log_term(), other.last_log_index()
        return (lt, li) >= (ot, oi)

    def apply_committed(self):
        # sm[k] holds the command of log entry with index k+1, so the next
        # unapplied entry is always self.log[len(self.sm)].
        while self.commit_index > len(self.sm):
            entry = self.log[len(self.sm)]
            self.sm.append(entry["cmd"])

    def step_down(self, term):
        if term > self.term:
            self.term = term
            self.voted_for = None
            self.role = "follower"
            self.leader_id = None


class Cluster:
    def __init__(self, n=3):
        self.nodes = [Node(i + 1) for i in range(n)]
        self.leader = None

    # --- election ----------------------------------------------------
    def start_election(self, candidate_id):
        c = self.nodes[candidate_id - 1]
        if not c.alive:
            raise ValueError("dead node cannot campaign")
        c.term += 1
        c.role = "candidate"
        c.voted_for = c.id
        votes = 1
        for n in self.nodes:
            if n is c or not n.alive:
                continue
            if n.term > c.term:
                n.step_down(c.term + 1)  # already ahead; ignore
                continue
            n.step_down(c.term)  # updates term/role if higher/equal
            # grant vote if not voted this term and candidate log up-to-date
            if n.voted_for is None:
                # candidate's log must be >= voter's log
                if (c.last_log_term(), c.last_log_index()) >= (n.last_log_term(), n.last_log_index()):
                    n.voted_for = c.id
                    votes += 1
        if votes > len(self.nodes) / 2:
            self._become_leader(c)
        else:
            c.role = "follower"  # lost election; stay follower
        return votes

    def _become_leader(self, c):
        c.role = "leader"
        self.leader = c
        for n in self.nodes:
            if n is not c:
                n.leader_id = c.id
                n.role = "follower"

    # --- replication ---------------------------------------------------
    def propose(self, cmd):
        """Leader appends entry and replicates to followers."""
        if self.leader is None:
            raise RuntimeError("no leader")
        ld = self.leader
        entry = {"term": ld.term, "index": len(ld.log) + 1, "cmd": cmd}
        ld.log.append(entry)
        self._replicate(ld)
        self._advance_commits()
        return entry

    def _replicate(self, leader):
        """Send AppendEntries (simplified: direct calls, one round)."""
        for n in self.nodes:
            if n is leader or not n.alive:
                continue
            prev_index = len(leader.log) - 1  # entry before the new one... simplify:
            # We send the full suffix from index 1 for catch-up simplicity?
            # Proper Raft sends only missing entries. Implement minimal:
            # follower deletes conflicting suffix and appends leader entries
            # it lacks, provided prev_log matches at the boundary.
            # Boundary = leader's last entry index - len(new entries)+1.
            # For simplicity we replicate ALL entries not yet on follower
            # when logs are consistent at follower's last index.
            self._append_entries(leader, n)

    def _append_entries(self, leader, follower):
        # find first index where follower log differs/missing
        flen = len(follower.log)
        # prev_log_index = flen (entries before that must match)
        prev_index = flen
        if prev_index > 0:
            if prev_index > len(leader.log):
                return  # follower ahead; ignore (simplification)
            le, fe = leader.log[prev_index - 1], follower.log[prev_index - 1]
            if le["term"] != fe["term"] or le["index"] != fe["index"]:
                # conflict: truncate follower at first divergence
                # find first mismatch
                i = 0
                while i < min(len(leader.log), len(follower.log)) and \
                        leader.log[i] == follower.log[i]:
                    i += 1
                follower.log = follower.log[:i]
                prev_index = i
        # entries to send = leader.log[prev_index:]
        new_entries = leader.log[prev_index:]
        follower.log.extend(new_entries)
        # update follower commit to min(leader.commit_index, last new idx)
        follower.commit_index = min(leader.commit_index, len(follower.log))
        follower.apply_committed()
        follower.term = max(follower.term, leader.term)
        follower.role = "follower"
        follower.leader_id = leader.id

    def _advance_commits(self):
        leader = self.leader
        # highest N replicated on majority AND in current term
        for n in range(len(leader.log), leader.commit_index, -1):
            entry = leader.log[n - 1]
            if entry["term"] != leader.term:
                continue  # only commit current-term entries directly
            count = 1  # leader itself
            for node in self.nodes:
                if node is leader or not node.alive:
                    continue
                if len(node.log) >= n and node.log[n - 1]["term"] == entry["term"]:
                    count += 1
            if count > len(self.nodes) / 2:
                leader.commit_index = n
                leader.apply_committed()
                # propagate commit to followers via empty append
                for f in self.nodes:
                    if f is not leader and f.alive:
                        f.commit_index = min(leader.commit_index, len(f.log))
                        f.apply_committed()
                return

    # --- queries ---------------------------------------------------------
    def state_machines(self):
        return {n.id: list(n.sm) for n in self.nodes if n.alive}


if __name__ == "__main__":
    c = Cluster(3)
    c.start_election(1)
    print("leader:", c.leader.id)
    c.propose("set x=1")
    c.propose("set y=2")
    print("sm:", c.state_machines())
