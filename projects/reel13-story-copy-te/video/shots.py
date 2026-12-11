"""Mouth sets per talking shot. HD = drawings' 1440-wide px. Each "face" = one head pose: box (x0, y0, x1, y1) that holds
the whole mouth of every shape, and the donor drawing (HI shot folder) for each shape:
C closed, S thin (consonants), E mid (e, i, weak a), A open, O round. Faces are chosen per reel frame (from, to)."""
SETS = {
 "s1-02": [dict(name="up", dir="s1anim/hd/02", f=(51, 140), box=(842, 1152, 1000, 1302), C="d05", S="d09", E="d08", A="d07"),
           dict(name="lean", dir="s1anim/hd/02", f=(151, 166), box=(792, 1180, 915, 1306), C="k-closed", S="d16", E="d16", A="d15", O="d17")],
 "s1-03": [dict(name="rest", dir="s1anim/hd/03", f=(218, 354), box=(645, 1200, 772, 1305), C="03-rest-closed", S="03-rest-ee", E="03-rest-slight", A="03-rest-aa")],
 "s1-04": [dict(name="m", dir="s1anim/hd/04", f=(354, 466), box=(830, 1040, 1100, 1150), C="d01", S="d05", E="d04", A="d03", B="d09", N="d06")],
 "s2-02": [dict(name="m", dir="s2anim/hd/02", f=(935, 1018), box=(865, 1170, 975, 1266), C="d02", S="d04", E="d03", A="d01", O="d08")],
 "s2-03": [dict(name="b", dir="s2anim/hd/03", f=(1034, 1088), box=(905, 1010, 1085, 1178), C="03-b-closed", S="03-b-slight", E="03-b-slight", A="03-b-aa", O="03-b-o")],
 "s3-02": [dict(name="m", dir="s3anim/hd/02", f=(1806, 1869), box=(970, 1035, 1082, 1122), C="02-smile", S="02-slight", E="02-ee", A="02-aa")],
 "s3-03": [dict(name="a", dir="s3anim/hd/03", f=(1869, 1967), box=(535, 1195, 705, 1335), C="03a-closed-open-plate", S="03a-slight-open-plate", E="03a-ee-open-plate", A="03a-aa-open-plate", O="03a-plate-open-plate"),
           dict(name="b", dir="s3anim/hd/03", f=(1967, 2057), box=(535, 1200, 710, 1335), C="03b-closed-open-plate", S="03b-ee-open-plate", E="03b-plate-open-plate", A="03b-aa-open-plate")],
 "s3-04": [dict(name="sad", dir="s3anim/hd/04", f=(2065, 2111), box=(588, 1580, 722, 1672), C="a-t100-b1-open-plate", S="a-t044-b1-open-ee", E="a-t100-b1-open-slight", A="a-t060-b1-open-aa", O="a-t100-b1-open-o2"),
           dict(name="smile", dir="s3anim/hd/04", f=(2127, 2184), box=(580, 1580, 722, 1672), C="a-t100-b1-open-fs-closed", S="a-t100-b1-open-fs-slight", E="a-t100-b1-open-fs-ee", A="a-t100-b1-open-fs-aa")],
 "s3-05": [dict(name="m", dir="s3anim/hd/05", f=(2196, 2236), box=(352, 1268, 446, 1332), C="05-plate", S="05-plate-slight", E="05-plate-ee2", A="05-plate-aa", O="05-plate-o2")],
 "s3-06": [dict(name="m", dir="s3anim/hd/06", f=(2239, 2341), box=(735, 1088, 848, 1176), C="06-cheek-closed-open", S="06-cheek-slight-open", E="06-cheek-ee-open", A="06-cheek-aa-open", O="06-L5-o-open")],
 "s4-41": [dict(name="a", dir="s456anim/hd/41", f=(2431, 2555), box=(868, 1165, 998, 1272), C="41-aclosed-o-e0-p", S="41-aslight-o-e0-p", E="41-aee-o-e0-p", A="41-aaa-o-e0-p"),
           dict(name="ab", dir="s456anim/hd/41", f=(2555, 2571), box=(778, 1044, 1000, 1275), C="41-aclosed-o-e0-p", S="41-aslight-o-e0-p", E="41-aee-o-e0-p", A="41-aaa-o-e0-p", h="41-ab-half", k="41-ab-closed", x="41-bplate-closed-e0-p", y="41-bplate-o-e0-p")],
 "s4-44": [dict(name="b", dir="s456anim/hd/44", f=(2957, 3076), box=(666, 1185, 762, 1262), C="b-open-plate", S="b-open-ee", E="b-open-slight", A="b-open-aa")],
 "s4-61": [dict(name="b", dir="s456anim/hd/61", f=(3400, 3547), box=(650, 1312, 746, 1368), C="q100b1-closed", S="q085b0-ee", E="q100b1-slight", A="q100b1-aa", O="q100b1-o", P="q100b1-press", Q="q100b1-press2"),
           dict(name="d", dir="s456anim/hd/61", f=(3557, 3708), box=(650, 1312, 746, 1366), C="d-closed", S="d-ee", E="d-slight", A="d-aa", O="d-o")],
}
