---
id: os-010
title: File Systems in Operating Systems
domain: operating_systems
subdomain: filesystems
abstract: The OS-level file system layer — the virtual file system (VFS) abstraction, file operations, directory structures, permission models, and the interaction between the OS and underlying file systems (ext4, XFS, NTFS, APFS).
keywords: [VFS, file system, inode, directory, permission, mount, file descriptor, filesystem abstraction]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Linux kernel documentation, filesystems", "POSIX file system standard"]
evidence_class: widely_accepted_practice
related: ["os-001", "os-009", "memstor-010", "memstor-011"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/10_filesystems_vfs.md
document_type: document
last_reviewed: 2026-11-25
---

# File Systems in Operating Systems






## 1. Introduction

The file system is the OS abstraction that provides a namespace for storing and retrieving data. It presents files and directories to applications, hiding the complexity of the underlying storage device. The OS provides a virtual file system (VFS) layer that abstracts over different file system implementations (ext4, XFS, NTFS, APFS), providing a consistent API for file operations.

This treatise covers the OS-level file system layer: the VFS abstraction, file operations, directory structures, permission models, and the interaction between the OS and underlying file systems. It builds on the memory management and storage treatises and complements the device driver treatise.

## 2. Virtual File System (VFS)

### 2.1 VFS purpose

VFS provides a uniform interface to different file systems. Applications use standard file operations (open, read, write, close); VFS translates these to file-system-specific operations. This allows the OS to support multiple file systems (ext4, XFS, NTFS, APFS, NFS, etc.) without applications needing to know which file system they're using.

### 2.2 VFS objects

VFS defines several key objects:

- **Superblock**: represents a mounted file system. Contains file system type, mount point, root inode, and file system-specific data.
- **Inode**: represents a file or directory. Contains metadata (permissions, owner, size, timestamps) and pointers to data blocks.
- **Dentry**: represents a directory entry (name → inode mapping). Cached for fast lookup.
- **File**: represents an open file. Contains file position, file operations, and a pointer to the inode.

### 2.3 VFS operations

VFS provides operations for each object:

- **Superblock operations**: mount, unmount, sync.
- **Inode operations**: create, unlink, mkdir, rmdir, lookup, permission check.
- **File operations**: read, write, mmap, ioctl, poll.
- **Dentry operations**: lookup, compare, hash.

## 3. File Operations

### 3.1 File lifecycle

**Create**: `open(path, O_CREAT)` creates a new file or opens existing. Returns a file descriptor.

**Read**: `read(fd, buf, count)` reads data from the file into a buffer.

**Write**: `write(fd, buf, count)` writes data from a buffer to the file.

**Close**: `close(fd)` closes the file and releases resources.

**Delete**: `unlink(path)` deletes a file; `rmdir(path)` deletes a directory.

### 3.2 File descriptors

A file descriptor is a small integer that identifies an open file. The OS maintains a per-process file descriptor table; each entry points to a file object (which contains the inode, file position, and file operations).

**Standard descriptors**: stdin (0), stdout (1), stderr (2).

### 3.3 File positions

Each open file has a file position (offset) that indicates where the next read/write will occur. `lseek()` changes the file position. `pread()`/`pwrite()` read/write at a specific offset without changing the file position.

## 4. Directory Structures

### 4.1 Directory as file

Directories are special files that contain entries mapping names to inodes. Each entry contains a name and an inode number (or pointer to the inode).

### 4.2 Directory operations

**Create directory**: `mkdir(path)` creates a new directory.

**List directory**: `readdir()` reads directory entries.

**Change directory**: `chdir(path)` changes the current working directory.

**Rename**: `rename(old, new)` renames a file or directory.

### 4.3 Directory structure types

**Flat**: all files in one directory. Simple but doesn't scale.

**Single-level**: directories contain files; no subdirectories. Limited.

**Two-level**: directories contain files and subdirectories. Common in early systems.

**Tree**: hierarchical directories (Unix/Linux, Windows). Most common.

**Acyclic graph**: directories can have multiple parents (hard links). Used in Unix/Linux.

**General graph**: directories can have cycles. Rarely used (can cause infinite loops).

## 5. Permission Models

### 5.1 Unix/Linux permissions

Unix/Linux uses a simple permission model:
- **Owner**: read, write, execute.
- **Group**: read, write, execute.
- **Other**: read, write, execute.

Permissions are stored in the inode's mode field. `chmod()` changes permissions; `chown()` changes ownership.

### 5.2 ACLs (Access Control Lists)

ACLs provide more fine-grained permissions than the simple Unix model. They allow specifying permissions for specific users and groups. Used in enterprise environments.

### 5.3 Windows permissions

Windows uses NTFS ACLs: permissions are specified for users and groups, with inheritance from parent directories. More complex than Unix permissions but more flexible.

## 6. File System Mounting

### 6.1 Mounting

Mounting attaches a file system to a directory in the existing file system hierarchy. After mounting, the mounted file system's files appear under the mount point.

**Operations**: `mount()` mounts a file system; `umount()` unmounts it.

### 6.2 Mount types

**Local mount**: mount a local file system (ext4, XFS, NTFS).

**Network mount**: mount a remote file system (NFS, SMB, CIFS).

**Special mount**: mount special file systems (proc, sysfs, devtmpfs, tmpfs).

## 7. File System Interaction

### 7.1 OS and file system

The OS interacts with file systems through VFS. VFS provides a consistent API; file systems implement the operations. The OS handles caching (page cache, dentry cache), buffering, and I/O scheduling.

### 7.2 File system drivers

File systems are implemented as drivers or modules. On Linux, file systems can be built-in or loadable modules. On Windows, file systems are implemented as file system drivers (FSDs).

### 7.3 File system caching

The OS caches file data in the page cache to reduce disk I/O. The dentry cache caches directory entries for fast lookup. These caches are managed by the kernel and are transparent to applications.

## 8. Special Files

### 8.1 Device files

Device files represent hardware devices (e.g., `/dev/sda`, `/dev/tty`). Reading/writing to a device file performs I/O on the device.

### 8.2 Pipes and FIFOs

Pipes and FIFOs are special files used for IPC. They appear in the file system namespace but don't store data on disk.

### 8.3 Sockets

Sockets can be represented as file descriptors for compatibility with file operations, but they're typically used through socket APIs.

## 9. Conclusion

The file system is a fundamental OS abstraction that provides a namespace for storing and retrieving data. The VFS layer abstracts over different file system implementations, providing a consistent API for applications. Understanding file operations, directory structures, permission models, and file system mounting is essential for systems programming and OS design. The treatises that follow examine device drivers, I/O, and other OS components in detail.

## 9. VFS Internals: Dentries, Inodes, and the Lookup Path

Section 2 named the four VFS objects but not how they cooperate on the hot path. Path resolution — turning `/usr/lib/libc.so.6` into an open file — is one of the most-executed operations in the entire kernel, and its design explains most of the caching machinery in VFS.

### 9.1 The dentry cache

A **dentry** (directory entry) caches one name→inode binding. The kernel maintains a global dentry hash table and a per-process **dentry cache**; each dentry also links to its parent, forming a tree mirroring the directory hierarchy. Crucially, dentries pin their inodes: an inode cannot be freed while a dentry references it.

When `open("/a/b/c")` runs, VFS walks the dentry tree. Each component lookup checks the dentry cache first; a **hit** costs a hash lookup and a refcount bump — no disk access. A **miss** calls the filesystem's `->lookup()` inode operation, which reads the directory's data blocks and allocates a new dentry for the result.

The dentry cache is thus the first line of defense against repeated path lookups (shells, `PATH` searches, dynamic linkers all hammer the same paths). Its size is bounded by memory pressure: under reclaim, clean dentries are evicted first, then inodes; dirty inodes go through writeback before eviction.

### 9.2 Inode lifecycle and `struct inode`

An inode is the filesystem's persistent identity for a file — distinct from the dentry (name binding) and the file (open instance). Key fields every Unix-like VFS shares:

- `i_mode`: file type (regular, directory, symlink, device, FIFO, socket) plus permission bits.
- `i_uid`, `i_gid`: owner and group.
- `i_size`: logical size in bytes.
- `i_atime`, `i_mtime`, `i_ctime`: access, modification, and inode-change (metadata) timestamps. `ctime` updates on chmod/chown/link-count changes — a frequent source of bugs when tools rely on mtime alone.
- `i_op`, `i_fop`: pointers to inode and file operation vectors — the polymorphism that lets one `read()` dispatch to ext4, XFS, NFS, or tmpfs.
- `i_mapping`: pointer to the address-space object managing the page cache for this inode.

Inode allocation is filesystem-specific: ext4 allocates inode numbers from block groups; tmpfs allocates them from a radix tree in RAM. The VFS only requires `iget()`/`iput()`-style refcounted lookup by `(sb, ino)`.

### 9.3 The file object and descriptor table

`struct file` represents one **open instance**: it holds `f_pos` (the shared file offset), `f_op` (file operations), `f_inode`, `f_mode` (read/write/append flags from `open()`), `f_cred` (the credentials captured at open time — this is why dropping privileges after open doesn't revoke access), and `f_count` (refcount). All `dup()`/`fork()`-inherited descriptors share the same `struct file`, so they share `f_pos` — the classic reason `lseek` on one descriptor affects its duplicates.

The per-process file descriptor table maps small integers to `struct file *`. `open()` allocates the lowest free descriptor (or honors `O_CLOEXEC` semantics); `fcntl(F_DUPFD)` duplicates within the table; `close()` drops the refcount and frees the `struct file` when it hits zero — which is when buffered dirty pages get scheduled for writeback.

### 9.4 Path resolution pseudocode

```
resolve(path):
    if path starts with '/':
        dentry = current->fs->root          # or fs->pwd for relative
    else:
        dentry = current->fs->pwd
    for component in path.split('/'):
        if component == '' or '.': continue
        if component == '..':
            dentry = dentry->d_parent; continue
        # fast path: dentry cache
        child = dcache_lookup(dentry, component)
        if child == NULL:
            child = dentry->d_inode->i_op->lookup(dentry->d_inode, component)
            # -> may read directory blocks, allocate inode, negative-dentry cache
        if last component: return child
        dentry = child   # must be a directory to continue
    return dentry
```

Two subtleties: `..` resolution uses the dentry tree's parent links, which is why bind mounts and `chroot` need special care (the kernel tracks mount crossings during lookup); and the **nameidata** walk holds references on each intermediate dentry so concurrent renames can't free them mid-resolution.

## 10. POSIX Semantics That Bite

The VFS contract is defined less by data structures than by the edge-case semantics POSIX pins down. These are the behaviors that distinguish a correct filesystem implementation from a plausible one.

### 10.1 Atomicity and durability

- `write()` returning success means the bytes reached the kernel, **not** the disk. Durability requires `fsync()`/`fdatasync()` (or `O_DSYNC`/`O_DIRECT` open flags). Applications that crash between `write` and `fsync` can lose acknowledged data — the classic database log-protocol bug.
- `rename()` within a filesystem is atomic: readers see either the old or new name, never a partial state. Across filesystems it is not — `rename` fails with `EXDEV` and callers must copy+unlink.
- `O_APPEND` makes each `write` atomically seek-to-end+write (on POSIX systems, with `O_APPEND` the kernel performs the seek and write as one operation under the inode lock), which is why log files use it.

### 10.2 Sparse files and holes

A file may have logical size 1 TiB while occupying few blocks: unwritten regions are **holes** that read back as zeros. `lseek(fd, offset, SEEK_SET)` past EOF then write creates a sparse file. Filesystems detect all-zero blocks and store only a hole marker — `du` reports real blocks while `ls -l` reports logical size. Sparse files break naive "size = disk usage" assumptions in backup and quota tools.

### 10.3 Hard links, symlinks, and `..`

- **Hard links** are additional directory entries pointing to the same inode; `link()` increments `i_nlink`. Deleting a file (`unlink`) only removes one name; the inode and data survive until `i_nlink` reaches zero. You cannot hard-link directories (would create cycles) or cross filesystems (inode numbers are per-filesystem).
- **Symlinks** are inodes of type `S_IFLNK` whose "data" is a path string, resolved recursively by the kernel during lookup (with `ELOOP` after `SYMLOOP_MAX` ≈ 40 nested resolutions). `readlink()` reads the target without following.
- `open("file", O_NOFOLLOW)` refuses to traverse a final-component symlink — the standard defense against `/tmp` symlink races.

### 10.4 Permissions and special bits

Beyond rwx: `setuid`/`setgid` bits cause exec'd programs to run with the file's owner/group credentials; the sticky bit on directories (`/tmp`, mode `1777`) restricts deletion to file owners; capabilities (Linux) subdivide root into ~40 fine-grained privileges; ACLs extend the 9-bit mode with per-user/group entries stored in extended attributes (`system.posix_acl_access`).

## 11. Filesystem Implementations Compared

The VFS makes filesystems interchangeable, but they differ enormously below the interface. A comparison grounded in standard textbook/OS knowledge:

| Feature | ext4 | XFS | Btrfs | APFS | NTFS |
|---|---|---|---|---|---|
| Journal | Yes (ordered mode) | Journal for metadata | COW metadata+data | COW, snapshot-based | Yes ($LogFile) |
| Allocation | Block groups, extents | Extents, allocation groups | B-trees, subvolumes | Extents, containers | MFT records + runs |
| Checksums | Metadata | Metadata | Data+metadata | Metadata | Optional |
| Snapshots | No (LVM/fsfreeze workarounds) | No | Native, cheap | Native, Time Machine | VSS-based |
| Max file size | 16 TiB | 8 EiB | 16 EiB | 8 EiB | ~16 EiB |
| Fragmentation strategy | Delayed allocation, extents | Allocation groups isolate | COW + online defrag | COW clones | NTFS tends to fragment |

** Journaling** is the key reliability mechanism: a small log records metadata updates before they're applied, so a crash mid-write leaves the filesystem consistent (metadata-wise) after replay. ext4's default `data=ordered` mode journals only metadata but forces data blocks to disk before the metadata commit — a middle ground between `data=journal` (safe, slow) and `data=writeback` (fast, riskier). Full data journaling duplicates every write; COW filesystems like Btrfs and APFS get consistency differently — writes go to new locations, so a crash can only orphan or leak blocks, never corrupt committed state, and the "journal" is implicit in the tree structure.

## 12. Worked Example: `open`/`read`/`close` Trace

Trace `fd = open("/etc/hostname", O_RDONLY); n = read(fd, buf, 4096); close(fd);` through the stack:

1. `open`: VFS `do_sys_open` → path walk → dentry/inode lookup (likely dentry-cache hits) → permission check via `inode_permission()` → allocate `struct file`, install fd in the process table → return fd (say 3).
2. `read`: fd → `struct file` → `f_op->read_iter` → for ext4, `generic_file_read_iter` → page-cache lookup per page: **hit** → copy page to user buffer via `copy_to_user`; **miss** → allocate page, submit readahead I/O, block task, wake on completion. Each page fault-equivalent here is a buffer-cache miss, not a page fault — the kernel's address space already maps the cache pages.
3. `close`: `fput` → refcount zero → `f_op->release` → mark inode atime-dirty → schedule writeback if needed → free `struct file` and fd slot.

The crucial insight: after warmup, `read()` of a cached file is pure memory-to-memory copy — no disk, no page fault, just a syscall boundary crossing (~100–300 ns for the transition plus copy cost). This is why `sendfile()`/`splice()` exist: they move data kernel-side without ever copying to user memory.

## 13. Exercises

1. **Dentry pinning.** Explain why an inode cannot be freed while a dentry references it, and construct a scenario (rename + unlink racing `open`) that would corrupt state without dentry refcounting.
2. **Sparse file math.** A filesystem with 4 KiB blocks stores a sparse file of logical size 1 TiB with data in the first and last 4 KiB. Compute `du` vs `ls -l` output. What happens to `tar`/`rsync` when copying it?
3. **fsync semantics.** `write(fd, buf, n)` returns, then power is cut. Under `data=ordered` journaling, is `buf` guaranteed on disk? Under `data=writeback`? Justify with the journal ordering rules.
4. **Link counting.** `ln a b; rm a; echo x > b; rm b` — trace inode refcount and data-block lifetime through each step. What does `debugfs`/`stat` show mid-sequence?
5. **Path resolution.** Trace resolution of `dir/../dir/file` when `dir` is a symlink to `/tmp/x` and `/tmp` is a separate mount. Where do mount crossings occur?
6. **VFS polymorphism.** Sketch the `struct file_operations` entries a minimal read-only in-memory filesystem (like tmpfs-lite) must implement for `open`/`read`/`mmap` to work.

## 14. Mounts, Bind Mounts, and Namespaces

Mounting is more than attaching a filesystem; it reshapes the path-resolution tree that Section 9.1 described. When `mount -t ext4 /dev/sdb1 /mnt/data` runs, VFS attaches a new `vfsmount` object at the dentry `/mnt/data`, records the root dentry of the mounted filesystem, and marks the mountpoint dentry with a mount hashtable entry. Every subsequent path walk that reaches that dentry is **redirected** into the mounted filesystem's root — transparently to the caller, which simply sees different contents at `/mnt/data`.

Three consequences deserve attention:

- **Stacked mounts.** Mounting over an already-mounted directory stacks `vfsmount`s; unmounting reveals the layer below. This is how initramfs hands off to the real root filesystem at boot.
- **Bind mounts.** `mount --bind /home /mnt/home` attaches the *same* filesystem subtree at a second location without a new device — useful for chroot-like confinement and container volume mapping. Bind mounts of single files work too, which is exactly how `/etc/resolv.conf` is injected into containers.
- **Namespaces.** `unshare(CLONE_NEWNS)` gives a process a private copy of the mount table. Combined with pivot_root/chroot and bind mounts, this is the entire mechanism behind container filesystem isolation: the container sees a filesystem tree assembled from mounts, while the host's real tree is hidden by the namespace boundary. Because dentries/inodes are shared (the same underlying objects), file access control still applies uniformly.

`/proc/self/mounts` (or `mountinfo`) exposes this structure: each line records mount ID, parent ID, device, root within the filesystem, mount point, options, and optional fields for shared/slave propagation. Understanding `mountinfo` is essential for debugging container and NFS issues where a path resolves differently than expected.

## 15. Further Reading

- Silberschatz, Galvin & Gagne, *Operating System Concepts*, file-system chapter — VFS layering and directory structures.
- OSTEP, "File System Implementation" and "FSCK and Consistency" chapters — inode/directory mechanics and crash consistency.
- Linux kernel documentation: `Documentation/filesystems/`, `Documentation/filesystems/vfs.rst` — authoritative VFS API reference.
- `man 7 inode`, `man 2 open`, `man 5 proc` — POSIX-level semantics.
- ext4/XFS/Btrfs design documents (kernel docs and filesystem wikis) for on-disk layout details.
- McKusick et al., *The Design and Implementation of the FreeBSD Operating System*, file-system chapters — an excellent alternative-Unix perspective on VFS and UFS/FFS.
