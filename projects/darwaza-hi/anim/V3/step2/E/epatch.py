"""Shared step 1 overrides for builder3 (imported by build_e.py and e2_mattes.py so both see the same framing).
Polish R2 #4: E1-04's push ends at about 1.04 (was 1.02); E2 is locked at E1-04's end framing, so it follows."""
import seglib as S

V = S.V
V.E104_END[:] = V.toward(1.04, 50.0, 50.0)       # in place: E1-04's cam end and E2's still cams share this list
