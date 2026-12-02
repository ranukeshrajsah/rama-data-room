---
id: memstor-010
title: Filesystems
domain: memory_and_storage
subdomain: filesystems
abstract: The design and implementation of filesystems — file organization, directory structures, allocation strategies, journaling, copy-on-write, and the major filesystem families (ext4, XFS, Btrfs, APFS, NTFS, ZFS) and their trade-offs.
keywords: [filesystem, ext4, XFS, Btrfs, APFS, NTFS, ZFS, journaling, copy-on-write, inode, block allocation]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Linux kernel documentation", "ZFS documentation", "Apple APFS documentation"]
evidence_class: widely_accepted_practice
related: ["memstor-008", "memstor-011", "memstor-012", "memstor-015"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/10_filesystems.md
document_type: document
last_reviewed: 2026-11-25
---

# Filesystems

## 1. Introduction

A filesystem is the software layer that organizes data on storage devices into files and directories, providing a namespace and access control. Filesystems sit between the block device (SSD/HDD) and the OS/application, translating file operations (read, write, create, delete) into block I/O. They handle metadata (file names, sizes, permissions, timestamps), data allocation, and reliability (journaling, checksums, snapshots).

This treatise covers filesystem design principles — file organization, directory structures, allocation strategies, journaling, copy-on-write — and the major filesystem families (ext4, XFS, Btrfs, APFS, NTFS, ZFS) and their characteristics. It builds on the storage technology treatises and complements the distributed storage treatise.

## 2. Filesystem Fundamentals

### 2.1 Files and directories

A **file** is a sequence of bytes with metadata (name, size, permissions, timestamps, owner). A **directory** is a special file containing entries that map names to file metadata (inodes) or other directories. The filesystem provides a hierarchical namespace: `/home/user/documents/report.txt`.

### 2.2 Inodes

An **inode** (index node) stores file metadata: size, permissions, ownership, timestamps, and pointers to data blocks. The inode does not store the file name — that's in the directory entry. This separation allows hard links (multiple directory entries pointing to the same inode).

### 2.3 Block allocation

Files are stored in fixed-size blocks (typically 4 KB). The filesystem allocates blocks to files using various strategies:

- **Contiguous**: allocate consecutive blocks. Fast for sequential I/O but causes external fragmentation.
- **Linked**: each block contains a pointer to the next. Simple but slow for random access (must traverse links).
- **Indexed**: use an index block (or tree of index blocks) to map file offsets to block addresses. Fast for random access but overhead for small files.
- **Extent-based**: allocate contiguous runs (extents) of blocks. Combines contiguous allocation's speed with indexed allocation's flexibility. Used by XFS, Btrfs, APFS.

### 2.4 Directory structures

Directories can be implemented as:
- **Linear list**: simple but slow for large directories.
- **Hash table**: fast lookup but complex to maintain.
- **B-tree**: balanced tree for efficient lookup and insertion. Used by ext4 (htree), XFS, Btrfs.
- **Extent trees**: for extent-based filesystems, directories may use extent trees for file data.

## 3. Journaling and Reliability

### 3.1 The consistency problem

Filesystems must maintain consistency across crashes. If a write is interrupted (power loss, crash), the filesystem may be left in an inconsistent state (e.g., a file's metadata says it's 10 blocks but only 5 were written). Journaling solves this by logging changes before committing them.

### 3.2 Journaling modes

**Write-ahead logging (WAL)**: log all metadata changes to a journal before writing to the main filesystem. On crash recovery, replay the journal to restore consistency. This is the most common approach (ext4, XFS, NTFS).

**Copy-on-write (CoW)**: never overwrite data in place; write new data to new blocks and update pointers. On crash, the old data is still intact. Used by ZFS, Btrfs, APFS. CoW provides snapshots and checksums for free but has write amplification overhead.

**Log-structured**: treat the entire filesystem as a log; writes append to the log and old data is garbage collected. Used by some research filesystems.

### 3.3 Checksums and self-healing

Modern filesystems (ZFS, Btrfs) use checksums for all metadata and data blocks. On read, the checksum is verified; if it fails, the filesystem can repair the block from a redundant copy (RAID-Z, mirrors) or report an error. This detects silent data corruption — a critical feature for data integrity.

## 4. Major Filesystem Families

### 4.1 ext4 (Linux)

ext4 is the default filesystem for most Linux distributions. It's a journaling filesystem with extents (for efficient large file storage), delayed allocation (batching writes), and online resizing. It's mature and well-supported but lacks some modern features (no snapshots, no checksums for data, no compression).

**Features**: journaling, extents, delayed allocation, online resize, encryption (fscrypt), casefolding.
**Limitations**: no snapshots, no data checksums, no built-in RAID.

### 4.2 XFS (Linux)

XFS is a high-performance journaling filesystem designed for large files and high concurrency. It uses extents, allocation groups (for parallel allocation), and delayed allocation. XFS is the default on RHEL/CentOS and is used in HPC and enterprise environments.

**Features**: extents, allocation groups, delayed allocation, online resize, reflink (for CoW clones), project quotas.
**Limitations**: no snapshots (requires external tools), no data checksums (metadata only), complex recovery.

### 4.3 Btrfs (Linux)

Btrfs is a modern CoW filesystem with snapshots, checksums, compression, and RAID-Z. It's designed to replace ext4 but has had stability issues in production.

**Features**: CoW, snapshots, checksums, compression (zlib, lzo, zstd), RAID-Z, subvolumes, send/receive.
**Limitations**: stability concerns, write amplification, complex tuning.

### 4.4 APFS (macOS/iOS)

APFS is Apple's modern filesystem, designed for flash storage. It uses CoW, snapshots, encryption, and space sharing. It's optimized for SSDs and mobile devices.

**Features**: CoW, snapshots, encryption (AES-256), space sharing, sparse files, clone files.
**Limitations**: proprietary, limited third-party support, no RAID (uses CoreStorage/AppleRAID).

### 4.5 NTFS (Windows)

NTFS is the default filesystem for Windows. It uses journaling, ACLs, compression, encryption (EFS), and ADS (alternate data streams). It's mature and feature-rich but complex.

**Features**: journaling, ACLs, EFS encryption, compression, ADS, quotas, hard links.
**Limitations**: complex, proprietary, limited POSIX compatibility.

### 4.6 ZFS (Solaris/FreeBSD/Linux)

ZFS is a combined filesystem and volume manager with CoW, checksums, compression, RAID-Z, snapshots, and deduplication. It's designed for data integrity and scalability.

**Features**: CoW, checksums, compression, RAID-Z, snapshots, deduplication, send/receive, encryption.
**Limitations**: memory-hungry, complex tuning, license issues (CDDL vs. GPL).

## 5. Advanced Features

### 5.1 Snapshots

Snapshots provide point-in-time copies of the filesystem without copying data (using CoW or hard links). They're used for backups, versioning, and fast recovery. Btrfs, ZFS, and APFS support native snapshots; ext4 requires external tools (LVM, dm-snapshot).

### 5.2 Compression and deduplication

**Compression**: reduces storage usage by compressing file data. ZFS, Btrfs, and APFS support transparent compression (zlib, lzo, zstd). Compression trades CPU for storage.

**Deduplication**: eliminates duplicate blocks. ZFS supports deduplication (with significant memory overhead); Btrfs has limited dedup support. Deduplication is useful for backup and virtual machine storage but can hurt performance.

### 5.3 Encryption

Modern filesystems support transparent encryption: data is encrypted at rest, decrypted on read. ext4 (fscrypt), APFS (AES-256), ZFS (native encryption), and Btrfs (experimental) support encryption. Encryption protects against physical theft but adds CPU overhead.

### 5.4 Online resizing and defragmentation

Filesystems can be resized online (grow/shrink) without unmounting. ext4, XFS, Btrfs, and ZFS support online resizing. Defragmentation is less critical with extent-based filesystems but may still be needed for heavily fragmented files.

## 6. Performance Considerations

### 6.1 Allocation strategies

Extent-based allocation (XFS, Btrfs, APFS) reduces fragmentation and improves sequential I/O. Delayed allocation batches writes, improving throughput. Allocation groups (XFS) allow parallel allocation across CPUs.

### 6.2 Journaling overhead

Journaling adds write overhead (must write to journal before main filesystem). For write-heavy workloads, CoW filesystems (ZFS, Btrfs) may have higher write amplification but better consistency guarantees.

### 6.3 Caching

The OS page cache caches frequently accessed data in RAM, reducing disk I/O. Filesystem-specific caches (ZFS ARC, Btrfs) provide additional caching. Cache tuning (e.g., ARC size) is critical for performance.

## 7. ext4 Layout: Block Groups, Inodes, and the Journal

ext4 organizes the disk into **block groups**, each containing:

```
Block Group N
├── Superblock copy (group 0,1, powers of 3,5,7)
├── Group descriptor table
├── Block bitmap (which blocks are free)
├── Inode bitmap (which inodes are free)
├── Inode table (inode_size bytes per inode, typically 256)
└── Data blocks
```

This layout keeps metadata and data for related files close together — a directory's inodes and its files' data blocks tend to land in the same or adjacent groups, improving locality. The **inode** contains: mode/permissions, owner, size, timestamps, block pointers (12 direct + 1 indirect + 1 double-indirect + 1 triple-indirect for ext4's 48-bit addressing), and extent tree information (ext4 uses extents — contiguous block runs — instead of the old indirect-block scheme).

The **journal** lives in the inode table area (internal journal) or a dedicated block group. In `data=ordered` mode (default), file data is written to disk *before* the metadata commit that references it — preventing the "zero-length file after crash" problem where metadata points to unwritten data blocks.

### 7.1 extents vs. indirect blocks

ext3 used indirect blocks: each file's block pointers pointed to blocks containing more pointers, up to triple-indirect for huge files. Random access required walking multiple pointer levels — O(log n) disk reads. ext4's **extents** store runs of contiguous blocks: a 1 GB contiguous file might need only a handful of extent entries instead of thousands of indirect blocks. This dramatically improves large-file performance and reduces metadata overhead.

## 8. XFS: Allocation Groups and Extents

XFS divides the filesystem into **allocation groups (AGs)** — typically 4+ AGs per filesystem, each with its own inode table, free-space B-tree, and journal segment. Files are striped across AGs for parallelism: concurrent writes to different files go to different AGs, avoiding lock contention. XFS uses **extents** (like ext4) but with a more sophisticated free-space management: each AG maintains a B+tree of free extents, enabling fast allocation of large contiguous regions.

XFS excels at large files and parallel I/O: its allocation groups scale to hundreds of threads, and its delayed allocation (buffering writes in memory before committing to disk) improves write coalescing. It's the default filesystem on RHEL for large-scale storage and is used by databases (Oracle, PostgreSQL) that need predictable large-file performance.

## 9. Btrfs: Copy-on-Write Everything

Btrfs takes a fundamentally different approach: **copy-on-write (COW)** for all metadata and data. When a file is modified, Btrfs writes the new data to a new location and updates the metadata to point to it — the old data remains until no references exist. This enables:

- **Snapshots**: instant, space-efficient point-in-time copies (just reference the old extents).
- **Checksums**: every data and metadata block has a CRC32C checksum; corruption is detected on read.
- **RAID**: built-in RAID-0/1/10 (and experimental RAID-5/6) at the filesystem level.
- **Compression**: transparent zstd/lzo compression per-file or per-directory.

The trade-off: COW fragments files over time (writes go to new locations), so periodic defragmentation (`btrfs filesystem defragment`) is needed for write-heavy workloads. Btrfs is mature on single-device and RAID-1 configurations but RAID-5/6 remains experimental — many production users stick to RAID-1 or use ZFS instead for parity.

## 10. Path Resolution and the VFS Layer

Every filesystem operation goes through the kernel's **Virtual File System (VFS)** layer, which provides a unified interface (`open`, `read`, `write`, `mmap`, `ioctl`) regardless of the underlying filesystem. The VFS defines:

- **`struct inode`**: metadata about a file (permissions, size, timestamps, block pointers).
- **`struct dentry`**: directory entry cache — maps path components to inodes, accelerating repeated lookups.
- **`struct file`**: an open file description (file position, flags, ops pointer).
- **`struct super_block`**: filesystem-level state (mount options, operations table).

Path resolution walks the dentry cache: `/home/user/file` → lookup `home` in root dentry → lookup `user` in home's dentry → lookup `file`. Each lookup may hit the dentry cache (fast) or go to the filesystem's `lookup` operation (slow, disk I/O). The dentry cache is LRU-managed and can be inspected via `/proc/sys/fs/dentry-state`.

### 10.1 Hard links vs. symlinks vs. bind mounts

- **Hard links**: two directory entries pointing to the same inode. `ln file link` creates a second name; both names share data and metadata. Can't link directories (except `.`/`..`) or cross filesystems. Deleting one name doesn't delete data until the last link is removed.
- **Symlinks**: a file containing a path string. `ln -s target link` creates a pointer; the kernel resolves it on access. Can point anywhere (including nonexistent paths), can link directories, but adds a resolution step and can create loops (ELOOP error).
- **Bind mounts**: mount a file or directory onto another location without copying. `mount --bind /old /new` makes `/old`'s contents appear at `/new`. Used for chroot-like isolation, container filesystem layering, and exposing single files (e.g., `/etc/resolv.conf` in containers).

## 11. Filesystem Selection: A Practical Guide

| Workload | Recommended FS | Why |
|---|---|---|
| General-purpose Linux server | ext4 or XFS | Mature, stable, good performance |
| Large files (>1 TB), parallel I/O | XFS | Allocation groups scale, extents efficient |
| Snapshots, checksums, CoW | Btrfs or ZFS | Built-in integrity and versioning |
| ZFS features (RAID-Z, dedup) | ZFS | Best-in-class integrity, but RAM-hungry |
| macOS/iOS | APFS | Optimized for flash, snapshots, encryption |
| Windows | NTFS | Journaling, compression, encryption, ACLs |
| Embedded/IoT | ext4, SquashFS, UBIFS | Small footprint, flash-friendly |

The choice often comes down to ecosystem: Linux servers default to ext4/XFS; ZFS/Btrfs for integrity-critical; APFS for Apple; NTFS for Windows. Performance differences are workload-dependent — XFS may edge out ext4 on large parallel writes, Btrfs on snapshot-heavy workloads, but all are "fast enough" for most uses.

## 12. Exercises

1. **ext4 block-group inspection.** Use `dumpe2fs -h /dev/sda1` and `debugfs` to examine a real ext4 filesystem: block size, inode size, block group count, journal location. Create a file and trace its inode and block allocation with `debugfs -R "stat <inode>"`.

2. **Journaling mode comparison.** Mount an ext4 filesystem with `data=journal`, `data=ordered`, and `data=writeback` (in a VM). Run a write-heavy benchmark and measure throughput for each mode. Explain the durability/performance trade-off.

3. **XFS allocation group behavior.** Create an XFS filesystem with 8 AGs and run parallel writers to different files. Use `xfs_bmap` to see which AGs each file's extents land in, and explain how this avoids lock contention.

4. **Btrfs snapshot test.** Create a Btrfs subvolume, write data, take a snapshot, modify the original, and verify the snapshot preserves the old data. Measure the space overhead of snapshots vs. full copies.

5. **Filesystem fragmentation.** Write a file, delete every other block's worth of data (via `fallocate` punch holes), then measure read performance before/after defragmentation. Compare ext4 `e4defrag` vs. Btrfs `defrag` vs. XFS `xfs_fsr`.

6. **Journal recovery test.** In a VM, mount ext4 with `data=ordered`, write files, then hard-reset the VM mid-write (`echo b > /proc/sysrq-trigger` or kill the VM). On reboot, verify no zero-length files or orphaned blocks remain. Repeat with `data=writeback` and document the difference.

7. **Dentry cache pressure.** Create 1 million files in a directory tree, then measure `dentry` cache usage via `/proc/sys/fs/dentry-state` and `/proc/meminfo` (SReclaimable). Access a subset repeatedly and observe hit rates via `perf stat -e dentry-cache-lookups` if available.

8. **APFS vs. ext4 feature comparison.** Research APFS's clonefile, snapshots, and space sharing. Write a comparison table of features across APFS, ext4, XFS, Btrfs, ZFS, and NTFS, noting which are production-ready vs. experimental.

## 13. Conclusion

Filesystems are the software layer that makes storage usable, providing a namespace, access control, and reliability. The choice of filesystem depends on the workload (performance, reliability, features) and the platform (Linux, Windows, macOS). Modern filesystems (ZFS, Btrfs, APFS) offer advanced features like snapshots, checksums, and compression, while traditional filesystems (ext4, XFS, NTFS) remain widely used for their maturity and simplicity. Understanding filesystem design is essential for storage system administration and performance tuning.

## 14. Journaling Internals: The Three Modes

ext3/ext4's `data=` mount option exposes three journaling modes with different durability/performance trade-offs:

| Mode | What is journaled | Crash consistency | Performance |
|---|---|---|---|
| `data=journal` | Data + metadata | Strongest — all data in journal | Slowest — every write goes through journal |
| `data=ordered` (default) | Metadata only; data written before commit | Good — prevents zero-length files | Fast — data written once, metadata journaled |
| `data=writeback` | Metadata only; data may be written after commit | Weaker — files may contain stale data after crash | Fastest — no ordering guarantee |

`data=ordered` is the sweet spot: file data blocks are flushed to disk *before* the metadata commit that references them, so a crash can't leave a file whose metadata says "10 blocks" but whose data blocks contain garbage. `data=writeback` skips this ordering for speed — after a crash, files may have correct metadata but stale data blocks (the old contents remain until overwritten). `data=journal` journals everything — strongest consistency but doubles write amplification.

The journal itself is a circular log in a dedicated inode or block group. Transactions are grouped: metadata changes accumulate in memory, then commit as a single atomic unit — either all changes are journaled and applied, or none are. On mount after a crash, the kernel replays the journal to restore consistency.

## 15. Copy-on-Write Filesystem Mechanics

CoW filesystems (ZFS, Btrfs, APFS) never modify data in place. When a block is updated:

1. **Allocate** a new block (from the free-space allocator).
2. **Write** the new data to the new block.
3. **Update metadata** to point to the new block — the metadata update itself is CoW, so it goes to a new metadata block too.
4. **Free** the old block once no references remain (snapshots may keep it alive).

This creates a chain of block pointers — the "block tree" — where each level points to the next. Snapshots work by keeping a reference to the old root block: the snapshot's root points to the pre-update tree, while the live filesystem's root points to the new tree. Both share unchanged blocks; only modified blocks are duplicated. This is why snapshots are instant and space-efficient — a snapshot of a 1 TB filesystem with 1 GB of changes costs ~1 GB, not 1 TB.

The trade-offs:
- **Write amplification**: every write allocates new blocks; old blocks become garbage until freed. Heavy random writes fragment the free space and increase GC pressure.
- **Fragmentation**: files become non-contiguous over time as blocks are rewritten to new locations. Periodic defragmentation or free-space compaction is needed for write-heavy workloads.
- **RAM overhead**: ZFS's ARC (Adaptive Replacement Cache) and Btrfs's metadata caches consume significant memory — ZFS recommends 1 GB RAM per 1 TB of storage minimum, more for dedup.

## 16. VFS Operations and the Filesystem Interface

The VFS layer defines a uniform interface that all filesystems implement. Key operations:

| VFS operation | Purpose | Filesystem implementation |
|---|---|---|
| `lookup` | Resolve path component to inode | Directory search, dentry cache |
| `create`/`mkdir` | Create file/directory | Allocate inode, update directory |
| `unlink`/`rmdir` | Remove file/directory | Free blocks, update directory |
| `read`/`write` | Data I/O | Block allocation, I/O scheduling |
| `mmap` | Memory-map file | Page cache integration |
| `fsync` | Flush to stable storage | Journal commit, device flush |
| `ioctl` | Filesystem-specific control | resize, snapshot, quota |

The VFS also handles:
- **Page cache**: caches file data pages in RAM, shared across processes. `mmap` and `read`/`write` both go through the page cache.
- **Dentry cache**: caches path→inode mappings, accelerating repeated lookups. LRU-managed, flushed under memory pressure.
- **Inode cache**: caches inode metadata.
- **Superblock**: per-mount filesystem state.

### 16.1 Writeback vs. write-through

The page cache uses **writeback** by default: writes go to the cache, marked dirty; the kernel flushes dirty pages to disk lazily (every 30 seconds or when memory pressure demands). `fsync`/`fdatasync` forces immediate flush. This is why `fsync` is critical for durability — without it, a crash can lose recently-written data still sitting in the page cache.

## 17. Filesystem Comparison: Feature Matrix

| Feature | ext4 | XFS | Btrfs | ZFS | APFS | NTFS |
|---|---|---|---|---|---|---|
| Journaling | Yes | Yes | CoW | CoW | CoW | Yes |
| Snapshots | No (external) | No | Yes | Yes | Yes | VSS |
| Checksums | Metadata only | Metadata only | Yes | Yes | Yes | No |
| Compression | No | No | Yes | Yes | Yes | Yes |
| Encryption | fscrypt | No | Experimental | Yes | Yes | EFS |
| RAID | No | No | RAID-0/1/10 | RAID-Z | No | Storage Spaces |
| Max volume | 1 EB | 8 EB | 16 EB | 256 ZB | 8 EB | 256 TB |
| Maturity | Very high | High | Medium | High | High | Very high |

The choice depends on workload: ext4/XFS for general-purpose; Btrfs/ZFS for integrity and snapshots; APFS for Apple; NTFS for Windows. ZFS's RAM requirements and CDDL license have limited adoption on Linux, but it's the gold standard for data integrity.
