"""One advisory M1/M2 lock across atlas clones and build directories for this user."""
from contextlib import contextmanager
import fcntl
import os
from pathlib import Path
import stat

from weekly_records import PIN

LOCK_DIRECTORY = Path("/tmp")


@contextmanager
def machine_build_lock(checkout):
    # The target pin is shared even when the same checkout is reached by multiple names.
    # Never unlink the lock file: waiting and subsequent callers must see the same inode.
    path = LOCK_DIRECTORY / f"rh-grh-{os.getuid()}-{PIN}.lock"
    fd = os.open(path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    try:
        attrs = os.fstat(fd)
        if attrs.st_uid != os.getuid() or not stat.S_ISREG(attrs.st_mode):
            raise ValueError("Unsafe machine-check lock")
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise ValueError("Another target G M1 or M2 run holds the machine lock") from exc
        yield
    finally:
        os.close(fd)
