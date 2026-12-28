"""The known bytes from +183 to +342 of an AppReadiness record: name, 16-byte number, channel. All public."""
import uuid, numpy as np
u = lambda s: np.array([b for c in s for b in (ord(c), 0)], "f8")
KNOWN = np.r_[u("Microsoft-Windows-AppReadiness"), np.frombuffer(uuid.UUID("f0be35f8-237b-4814-86b5-ade51192e503").bytes_le, "u1").astype("f8"), u("Microsoft-Windows-AppReadiness/Operational")]
