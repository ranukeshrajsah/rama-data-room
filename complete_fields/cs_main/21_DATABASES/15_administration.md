---
id: db-15-administration
title: "Database Administration and Operations"
domain: databases
subdomain: operations
description: "The practice of running databases in production: installation and configuration, capacity planning, backup and restore strategies, monitoring and alerting, performance tuning, user and security management, schema migrations, high availability, and disaster recovery. Covers PostgreSQL, MySQL, and cloud-managed services."
abstract: "This treatise covers the operational discipline of database administration. It addresses initial setup and configuration tuning, capacity planning (storage, memory, I/O), backup strategies (physical vs logical, PITR, testing restores), monitoring (key metrics, logging, alerting), performance tuning (query optimization, index management, vacuum/analyze), security (authentication, authorization, encryption, auditing), schema migration practices, high availability (replication, failover, connection pooling), and disaster recovery (RPO/RTO). Practical examples use PostgreSQL commands and configuration parameters applicable to other systems."
keywords: [database administration, DBA, backup, monitoring, performance tuning, security, HA, disaster recovery, PostgreSQL]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "PostgreSQL Administration documentation"
  - "MySQL/InnoDB Administration and Optimization"
  - "Google SRE Book — Database Reliability"
  - "AWS RDS, Azure Database, GCP Cloud SQL documentation"
evidence_class: widely_accepted_practice
related: [db-06-storage-engines, db-09-recovery, db-04-query-processing]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/15_administration.md
document_type: document
last_reviewed: 2026-11-25
---

# Database Administration and Operations







## 1. Installation and Configuration

### 1.1 PostgreSQL

```bash
# Install (Ubuntu)
sudo apt install postgresql postgresql-contrib

# Initialize and start
sudo systemctl start postgresql
sudo -u postgres psql
```

Key configuration file: `postgresql.conf`. Important parameters:

```ini
# Memory
shared_buffers = 4GB              # ~25% of RAM for dedicated DB
work_mem = 64MB                   # per-operation sort/hash memory
effective_cache_size = 12GB       # ~75% of RAM (OS + DB cache)
maintenance_work_mem = 1GB        # vacuum, create index

# Checkpoints
checkpoint_timeout = 15min
checkpoint_completion_target = 0.9
max_wal_size = 4GB
min_wal_size = 1GB

# Connections
max_connections = 200             # or use pgbouncer

# Autovacuum
autovacuum = on
autovacuum_vacuum_scale_factor = 0.2
autovacuum_analyze_scale_factor = 0.1

# Logging
log_min_duration_statement = 1000 # log slow queries >1s
log_line_prefix = '%t %u %d %a %p '
log_statement = 'ddl'             # or 'mod', 'all'
```

### 1.2 MySQL/InnoDB

Key file: `my.cnf`. Important parameters:

```ini
[mysqld]
innodb_buffer_pool_size = 8G       # ~70-80% of RAM for dedicated DB
innodb_log_file_size = 512M        # redo log size
innodb_flush_log_at_trx_commit = 1 # durability vs performance
innodb_io_capacity = 2000          # for SSDs
max_connections = 200
slow_query_log = ON
long_query_time = 1
```

### 1.3 Cloud-Managed Services

AWS RDS, Azure Database, GCP Cloud SQL automate backups, patching, failover. You still tune parameters via parameter groups; you lose OS-level access but gain operational simplicity.

## 2. Capacity Planning

### 2.1 Storage

- **Data size**: `pg_database_size()`, `pg_total_relation_size()` (PostgreSQL); `information_schema.TABLES` (MySQL).
- **Growth rate**: monitor over time; project 6–12 months ahead.
- **Index overhead**: typically 20–50% of table size; included in `pg_total_relation_size`.
- **WAL**: `pg_wal` can grow if replication lags or archiving fails; monitor and set `max_wal_size`.
- **Temp files**: sorts/hashes spill to disk if `work_mem` insufficient; monitor `temp_files` in `pg_stat_database`.

### 2.2 Memory

- **Shared buffers**: PostgreSQL ~25% RAM; MySQL InnoDB buffer pool ~70-80%.
- **Work mem**: per-operation; too high causes OOM with many connections; too low causes disk spills.
- **Connection overhead**: each connection ~5-10MB; use pooling (pgbouncer) for >100 connections.

### 2.3 I/O

- **IOPS**: monitor `pg_stat_io` (PG16+), `iostat`; SSDs handle more IOPS than HDDs.
- **Throughput**: sequential vs random; columnar/analytical workloads benefit from sequential.
- **Latency**: `pg_stat_statements` shows mean_exec_time; correlate with I/O wait.

## 3. Backup and Restore

### 3.1 Backup Types

- **Physical backup**: copy data files + WAL; fast restore; `pg_basebackup` (PostgreSQL), `xtrabackup` (MySQL), `RMAN` (Oracle).
- **Logical backup**: SQL dumps (`pg_dump`, `mysqldump`); portable; slower for large DBs.
- **Incremental**: only changed pages since last backup; `pg_basebackup` with WAL archiving, or tools like `wal-g`, `pgBackRest`.
- **Continuous archiving**: archive WAL segments for PITR.

### 3.2 PostgreSQL PITR

```bash
# Enable archiving
archive_mode = on
archive_command = 'cp %p /backup/wal/%f'

# Base backup
pg_basebackup -D /backup/base -Ft -z -P

# Restore to point in time
# Create recovery.signal
restore_command = 'cp /backup/wal/%f %p'
recovery_target_time = '2024-01-15 14:30:00'
```

### 3.3 Testing Restores

Backups are useless if untested. Regularly:
- Restore to a test instance.
- Verify data integrity (`pg_amcheck`, `mysqlcheck`).
- Measure restore time (RTO).
- Document and rehearse procedures.

### 3.4 RPO and RTO

- **RPO (Recovery Point Objective)**: max data loss; determined by backup/WAL frequency.
- **RTO (Recovery Time Objective)**: max downtime; determined by restore speed and automation.

For most OLTP: RPO < 5min (continuous WAL archiving), RTO < 1hr (automated failover). For critical systems: RPO=0 (synchronous replication), RTO<5min.

## 4. Monitoring and Alerting

### 4.1 Key Metrics

**PostgreSQL**:
- `pg_stat_activity`: active connections, long queries, idle in transaction.
- `pg_stat_database`: transactions/sec, cache hit ratio, deadlocks, temp files.
- `pg_stat_user_tables`: seq scans vs index scans, dead tuples, autovacuum runs.
- `pg_stat_statements`: top queries by total time.
- `pg_locks`: lock waits, deadlocks.
- `pg_wal`: WAL generation rate, replication lag.

**MySQL**:
- `SHOW GLOBAL STATUS`: connections, queries/sec, slow queries, innodb_buffer_pool_reads vs reads.
- `performance_schema`: detailed instrumentation.
- `sys` schema: human-readable views.

**Cloud**: CloudWatch (AWS), Azure Monitor, GCP Cloud Monitoring.

### 4.2 Alerting

- **Critical**: replication lag > threshold, disk > 80%, connections > 90%, deadlocks spike, backup failure.
- **Warning**: slow queries, cache hit ratio drop, autovacuum lag, temp file spill.
- **Tools**: Prometheus + Grafana, Datadog, New Relic, pgBadger (PostgreSQL log analyzer).

### 4.3 Logging

- **Slow query log**: `log_min_duration_statement` (PostgreSQL), `slow_query_log` (MySQL).
- **Error log**: connection failures, crashes, checkpoint warnings.
- **Audit log**: DDL, privilege changes, sensitive data access (PostgreSQL `pgaudit`, MySQL audit plugin).

## 5. Performance Tuning

### 5.1 Query Tuning

- **EXPLAIN ANALYZE**: see actual vs estimated rows; identify seq scans on large tables.
- **Index audit**: unused indexes waste write I/O; missing indexes cause seq scans.
- **Statistics**: `ANALYZE` refresh; check `n_distinct` estimates.
- **Rewrite**: avoid functions on indexed columns; use sargable predicates; replace `OR` with `UNION ALL`.

### 5.2 Index Management

```sql
-- PostgreSQL: find unused indexes
SELECT schemaname, tablename, indexname, idx_scan
FROM pg_stat_user_indexes
WHERE idx_scan = 0 AND indexrelname NOT LIKE '%pkey%'
ORDER BY pg_relation_size(indexrelid) DESC;

-- Find bloated indexes
SELECT indexrelname, pg_size_pretty(pg_relation_size(indexrelid))
FROM pg_stat_user_indexes
ORDER BY pg_relation_size(indexrelid) DESC;
```

### 5.3 Vacuum and Analyze

- **Autovacuum tuning**: adjust scale factors for hot tables.
- **Manual vacuum**: during maintenance windows for large tables.
- **Analyze**: update statistics after bulk loads.

### 5.4 Connection Pooling

- **pgbouncer**: transaction pooling, session pooling, statement pooling.
- **PgBouncer modes**: transaction (most efficient), session, statement.
- **Application-side**: HikariCP (Java), psycopg2 pool, SQLAlchemy pool.

## 6. Security

### 6.1 Authentication

- **PostgreSQL**: `pg_hba.conf` (host-based auth); methods: md5, scram-sha-256, cert, LDAP, Kerberos, GSSAPI.
- **MySQL**: `mysql.user` table; auth plugins: caching_sha2_password, mysql_native_password, LDAP, PAM.

### 6.2 Authorization

- **Roles and privileges**: `GRANT SELECT ON table TO role`; `CREATE ROLE`.
- **Row-level security** (PostgreSQL 9.5+): `CREATE POLICY` for per-row access control.
- **Column-level privileges**: `GRANT SELECT (col1, col2) ON table TO user`.

### 6.3 Encryption

- **At rest**: disk encryption (LUKS, EBS encryption), TDE (Transparent Data Encryption) in PostgreSQL 14+? (not yet native; use pgcrypto or filesystem).
- **In transit**: SSL/TLS for client connections; `ssl = on` in `postgresql.conf`.

### 6.4 Auditing

- **PostgreSQL**: `pgaudit` extension; `log_statement = 'all'` for full audit.
- **MySQL**: audit plugins (Percona, MariaDB).
- **Cloud**: RDS audit logs, Azure SQL auditing, GCP Cloud SQL audit.

### 6.5 Best Practices

- Principle of least privilege: grant only needed permissions.
- Separate admin and app users; no superuser for apps.
- Rotate passwords; use IAM auth where available (RDS IAM, Cloud SQL IAM).
- Encrypt sensitive columns (pgcrypto, application-level).
- Network isolation: security groups, VPC, private endpoints.

## 7. Schema Migrations

### 7.1 Migration Tools

- **PostgreSQL**: Flyway, Liquibase, Alembic (SQLAlchemy), Rails migrations.
- **MySQL**: Flyway, Liquibase, Rails, Django migrations.
- **Zero-downtime**: tools like `pgroll` (PostgreSQL), `gh-ost` (GitHub's MySQL schema migration), `pt-online-schema-change` (Percona).

### 7.2 Best Practices

- **Version control**: migrations in git, reviewed like code.
- **Backward compatible**: add columns nullable or with defaults; avoid dropping/renaming in same release as code deploy.
- **Expand-contract**: add new column → migrate data → switch reads → drop old column (multiple releases).
- **Test on staging**: measure lock time, table rewrite size.
- **Online DDL**: PostgreSQL supports concurrent index creation; MySQL `ALGORITHM=INPLACE, LOCK=NONE`.

## 8. High Availability

### 8.1 PostgreSQL

- **Streaming replication**: physical (WAL-based) or logical (row-based).
- **Patroni**: HA solution with etcd/Consul/ZooKeeper for leader election.
- **pg_auto_failover**: simpler HA for PostgreSQL.
- **Cloud**: RDS Multi-AZ, Azure Database Geo-Replication, GCP Cloud SQL HA.

### 8.2 MySQL

- **Replication**: asynchronous/synchronous; semi-sync.
- **Group Replication**: built-in HA with Paxos.
- **InnoDB Cluster**: MySQL Shell + Group Replication + MySQL Router.
- **Orchestrator**: HA proxy with automatic failover.

### 8.3 Connection Pooling and Load Balancing

- **PgBouncer**: transaction pooling; multiple app servers → one DB.
- **HAProxy/Envoy**: TCP load balancing for read replicas.
- **Cloud**: RDS Proxy, Azure SQL Managed Instance connection redirect.

## 9. Disaster Recovery

### 9.1 Strategies

- **Backup + restore**: simplest; RTO = restore time.
- **Pilot light**: minimal standby; scale up on failover.
- **Warm standby**: running but idle replica; faster failover.
- **Multi-site active-active**: lowest RTO but highest complexity/cost.

### 9.2 Testing

- **Chaos engineering**: kill instances, partition networks, test failover.
- **Game days**: scheduled DR drills.
- **Runbooks**: documented procedures for common failures.

### 9.3 Cloud DR

- **Cross-region replication**: RDS cross-region read replicas, Azure Geo-Replication, GCP cross-region replicas.
- **Pilot light/warm standby**: minimal resources in DR region.
- **RPO/RTO**: typically RPO<5min, RTO<1hr for warm standby.

## 10. Monitoring Queries That Matter

Concrete SQL for the observability toolkit:

```sql
-- PostgreSQL: top queries by total time
SELECT queryid, calls, total_exec_time, mean_exec_time, rows,
       left(query, 120) AS query
FROM pg_stat_statements
ORDER BY total_exec_time DESC
LIMIT 20;

-- Table bloat estimate
SELECT relname, n_live_tup, n_dead_tup,
       round(100.0 * n_dead_tup / NULLIF(n_live_tup + n_dead_tup, 0), 1) AS dead_pct,
       last_autovacuum
FROM pg_stat_user_tables
WHERE n_dead_tup > 10000
ORDER BY n_dead_tup DESC;

-- Index usage: find unused indexes (candidates for DROP)
SELECT schemaname, relname, indexrelname, idx_scan,
       pg_size_pretty(pg_relation_size(indexrelid)) AS size
FROM pg_stat_user_indexes
WHERE idx_scan = 0 AND pg_relation_size(indexrelid) > 10*1024*1024
ORDER BY pg_relation_size(indexrelid) DESC;

-- Long-running / idle-in-transaction sessions blocking vacuum
SELECT pid, usename, state, now() - xact_start AS xact_age,
       now() - state_change AS idle_age, left(query, 80) AS query
FROM pg_stat_activity
WHERE state LIKE 'idle in transaction%' OR xact_start < now() - interval '5 minutes'
ORDER BY xact_start;

-- Lock waits
SELECT blocked.pid AS blocked_pid, blocked.query AS blocked_query,
       blocking.pid AS blocking_pid, blocking.query AS blocking_query
FROM pg_stat_activity blocked
JOIN pg_locks bl ON bl.pid = blocked.pid AND NOT bl.granted
JOIN pg_locks kl ON kl.locktype = bl.locktype AND kl.relation IS NOT DISTINCT FROM bl.relation
JOIN pg_stat_activity blocking ON blocking.pid = kl.pid AND kl.granted;

-- Replication lag
SELECT client_addr, state, sync_state,
       pg_wal_lsn_diff(pg_current_wal_lsn(), replay_lsn) AS replay_lag_bytes
FROM pg_stat_replication;
```

Each query answers a specific operational question: *what's slow, what's bloated, what's unused, what's stuck, what's lagging*. A production dashboard wires these to alerts: dead_pct > 20%, idx_scan = 0 on large indexes, replay_lag > 1GB, idle-in-transaction > 10min.

## 11. Backup and Restore: The Drill That Matters

A backup strategy is only as good as its last successful restore. Production checklist:

1. **Full backup**: `pg_basebackup` or `pg_dump` (logical) — nightly, retained 7 days.
2. **WAL archiving**: `archive_mode=on`, `archive_command` to S3/glacier — enables PITR to any second.
3. **Weekly restore test**: restore to a scratch instance, run `pg_amcheck`/`pg_verifybackup`, measure RTO.
4. **Quarterly DR failover**: promote a replica or restore from backup in a different region, verify app connectivity.
5. **Documented runbook**: step-by-step failover procedure with exact commands, tested by a human who's never done it before.

```bash
# PITR recovery: restore base backup, then replay WAL to a target time
# postgresql.conf / recovery.signal:
restore_command = 'aws s3 cp s3://backups/wal/%f %p'
recovery_target_time = '2026-11-24 03:00:00+00'
recovery_target_action = 'promote'
```

The metrics that matter: RPO (how much data loss is acceptable — WAL archiving every 5min → RPO ≤5min), RTO (how fast must service resume — warm standby → RTO ~minutes, cold restore → RTO ~hours). These drive architecture: synchronous replication for RPO=0, warm standby for RTO<5min, multi-region for disaster scenarios.

## 12. Exercises

1. **Query audit.** Run the monitoring queries above on a test database. Identify one table with bloat, one unused index, and one long-running transaction. Propose fixes.

2. **Backup sizing.** A 500 GB database with 5% daily change. Calculate storage needed for 30 days of daily full backups + WAL archiving. Compare to weekly full + daily incremental.

3. **PITR scenario.** A bad migration ran at 14:32 and corrupted 3 tables. Write the exact recovery procedure to restore to 14:31, preserving post-14:32 writes to unaffected tables (hint: `pg_dump` selective restore or table-level PITR).

4. **Replication lag triage.** A replica shows 30s lag. List five possible causes in order of likelihood and the diagnostic query for each.

5. **Capacity planning.** Given 6 months of growth data (10%/month), project storage, IOPS, and connection count needs. Identify which metric hits the wall first and when.

## 13. Summary

Database administration is the discipline of keeping databases fast, available, secure, and recoverable. It requires understanding internals (storage, WAL, MVCC), operational skills (backup, monitoring, tuning), and procedural discipline (migrations, DR testing). Cloud-managed services automate much of this but don't eliminate the need for tuning, monitoring, and planning. The best DBAs treat databases as critical infrastructure: monitored, tested, documented, and rehearsed.

## 14. On-Call Runbook: Common Incident Playbooks

A runbook converts tribal knowledge into repeatable procedure. Three canonical incidents:

### 14.1 Connection Exhaustion

**Symptoms**: `FATAL: sorry, too many clients already`, rising `idle in transaction` count, app timeouts.

1. Check `pg_stat_activity` grouped by state: `SELECT state, count(*) FROM pg_stat_activity GROUP BY 1;`
2. If `idle in transaction` dominates, find the culprit: `SELECT pid, usename, now()-xact_start AS age, left(query,80) FROM pg_stat_activity WHERE state LIKE 'idle in transaction%' ORDER BY xact_start;`
3. Kill offenders: `SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE state LIKE 'idle in transaction%' AND now()-xact_start > interval '10 minutes';` — verify with the app team first.
4. If connections are legitimately needed, deploy pgbouncer in transaction-pooling mode; raise `max_connections` only as a last resort.

### 14.2 Replication Lag Runaway

**Symptoms**: `replay_lag_bytes` growing, replica disk I/O saturated, conflicts in recovery conflicts log.

1. Check lag: `SELECT client_addr, replay_lsn, pg_wal_lsn_diff(pg_current_wal_lsn(), replay_lsn) AS lag FROM pg_stat_replication;`
2. Check replica resources: CPU, disk I/O (`iostat -x 1`), `recovery_min_apply_delay` settings.
3. Common causes: long-running query on replica holding back vacuum; `max_standby_streaming_delay` too low causing recovery conflicts; replica undersized.
4. Mitigate: cancel blocking queries, raise `max_standby_streaming_delay`, or pause writes temporarily.

### 14.3 Disk Full

**Symptoms**: `No space left on device`, WAL growth, failed autovacuum.

1. Find the hog: `pg_ls_waldir()`, `pg_database_size()`, `du -sh $PGDATA/*`.
2. WAL buildup usually means archiving is broken—check `archive_command` failures in logs; fix archive destination or temporarily move WAL to another volume.
3. Table/index bloat: `pg_repack` or `VACUUM FULL` (locks table) during maintenance window.
4. Alerting should fire at 70% disk, not 95%—leave headroom for emergency operations.

## 15. Tuning Worked Example: The Memory Budget

Given a dedicated PostgreSQL server with 64 GB RAM and NVMe SSDs, derive a sane configuration:

| Parameter | Value | Rationale |
|---|---|---|
| `shared_buffers` | 16 GB | ~25% of RAM; PostgreSQL relies on OS page cache too |
| `effective_cache_size` | 48 GB | shared_buffers + expected OS cache (~75% RAM) |
| `work_mem` | 64 MB | per sort/hash op; 200 connections × worst-case 4 ops × 64 MB = 51 GB theoretical max—too high; monitor `temp_files` and adjust |
| `maintenance_work_mem` | 2 GB | vacuum/CREATE INDEX faster |
| `max_connections` | 100 + pgbouncer | direct connections only from pooler |
| `wal_buffers` | 16 MB | auto-tuned but explicit for write-heavy |
| `random_page_cost` | 1.1 | NVMe ≈ sequential I/O cost |
| `effective_io_concurrency` | 200 | NVMe queue depth |

The `work_mem` math is the trap: PostgreSQL allocates it *per operation per connection*, so naive `work_mem = RAM/connections` ignores that a single query can use it several times (sort + hash + parallel workers). The correct approach: set conservatively, watch `pg_stat_database.temp_files`, and increase only if spilling is frequent and memory headroom exists.

## 16. Additional Exercises

6. **Runbook authoring.** Write a one-page runbook for "primary database unreachable" covering detection, triage (is it the DB or the network?), failover decision criteria, and post-incident verification.

7. **Memory audit.** Given `shared_buffers=8GB`, `work_mem=256MB`, `max_connections=500`, calculate worst-case memory and identify the misconfiguration.

8. **PITR edge case.** A replica is 2 hours behind when the primary fails. Walk through promoting the replica, quantifying data loss, and replaying WAL to close the gap.

9. **Migration rehearsal.** Plan a zero-downtime column type change (`varchar` → `text` is safe; `int` → `bigint` requires expand-contract). Write the migration steps.

## 17. Further Reading

- *Database Reliability Engineering* (Campbell & Majors, O'Reilly 2017).
- PostgreSQL official documentation, "Runtime Config" and "Backup and Restore" chapters.
- Google SRE Book, chapters on overload handling and addressing cascading failures.
- `pg_stat_statements` documentation and `pgBadger` for log analysis.

## 18. Transaction and Session Hygiene

Operational hygiene that prevents the most common production incidents:

- **No idle-in-transaction from apps**: any code path holding an open transaction while doing non-DB work (HTTP calls, file I/O) pins vacuum horizon and bloats tables. Set `idle_in_transaction_session_timeout = '60s'` (PG) to auto-kill offenders.
- **Statement timeouts**: `statement_timeout` prevents runaway queries from starving the instance; set per-role via `ALTER ROLE app SET statement_timeout = '30s'`.
- **Lock timeouts**: `lock_timeout = '5s'` fails fast instead of queueing behind a long DDL.
- **Prepared statements with pgbouncer**: transaction pooling breaks session-level prepared statements; use `max_prepared_statements` in pgbouncer 1.21+ or avoid them.
- **Scheduled VACUUM/ANALYZE windows**: autovacuum handles steady state, but after bulk loads run `ANALYZE` immediately—stale statistics cause bad plans for hours.

These settings are cheap insurance: they convert "mystery 3 AM outage" into "query failed fast with a clear error."

## 19. The DBA Checklist

A weekly/monthly operational rhythm that catches problems before users do:

**Daily**: replication lag, disk utilization, failed backups, error-log scan for new signatures, `pg_stat_activity` for stuck transactions.

**Weekly**: unused-index report, top-20 queries by total time, bloat check, slow-query log review, cert/password expiry audit.

**Monthly**: restore test to scratch instance, capacity projection vs actual growth, patch window review, DR runbook walkthrough, access review (who has superuser/replication roles).

**Quarterly**: full DR failover drill, major-version upgrade rehearsal on staging, RPO/RTO measurement vs targets, disaster-recovery documentation update.

The checklist matters because databases fail in boring, predictable ways—disk fills, stats go stale, backups silently break, indexes go unused—and boring failures are exactly what checklists catch.
