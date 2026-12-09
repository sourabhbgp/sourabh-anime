# Step 0 (baseline): each shot re-rendered UNCHANGED from its sources and diffed against r14m (mean abs per frame)

Chain = video/r14/render_r14l.py (r14f/r14h numbering). cab chain = r14m+356, airport +418, Mummy 55 +479. Trunk: render_r14h_s8.py with the floor face = r14m f1944 (as built, it used the decoded last S7 frame). Raw renders sit 2 to 4 levels off r14m (uniform, like the s5 package found); a fixed per-channel affine (tools/grade-*.json, fitted on the plain render) brings every shot to codec level. Flare: light only, done on r14m's own frames (no source needed).

## cab
```
cab: chain = r14m + 356; grade fit [(0.9937, -2.055), (0.9986, -2.184), (0.9908, -0.94)]
606 raw 3.43 graded 1.89 p99.9 29.7
607 raw 3.40 graded 2.00 p99.9 30.1
608 raw 3.41 graded 2.01 p99.9 30.1
609 raw 3.42 graded 2.04 p99.9 30.5
610 raw 3.44 graded 1.97 p99.9 29.6
611 raw 3.39 graded 2.04 p99.9 30.4
612 raw 3.42 graded 2.04 p99.9 30.3
613 raw 3.40 graded 2.05 p99.9 30.1
614 raw 3.43 graded 1.97 p99.9 29.5
615 raw 3.38 graded 2.05 p99.9 30.1
616 raw 3.39 graded 2.04 p99.9 30.1
617 raw 3.39 graded 2.06 p99.9 30.3
618 raw 3.41 graded 1.97 p99.9 29.5
619 raw 3.36 graded 2.05 p99.9 30.0
620 raw 3.39 graded 2.05 p99.9 29.9
621 raw 3.39 graded 2.07 p99.9 30.2
622 raw 3.40 graded 1.98 p99.9 29.3
623 raw 3.36 graded 2.06 p99.9 29.8
624 raw 3.39 graded 2.08 p99.9 30.1
625 raw 3.39 graded 2.09 p99.9 30.0
626 raw 3.41 graded 2.01 p99.9 29.5
627 raw 3.36 graded 2.08 p99.9 29.9
628 raw 3.37 graded 2.06 p99.9 29.8
629 raw 3.37 graded 2.08 p99.9 29.7
630 raw 3.39 graded 1.99 p99.9 29.3
631 raw 3.35 graded 2.07 p99.9 30.0
632 raw 3.38 graded 2.08 p99.9 29.7
633 raw 3.37 graded 2.09 p99.9 30.0
634 raw 3.39 graded 2.02 p99.9 29.3
635 raw 3.35 graded 2.10 p99.9 29.7
636 raw 3.38 graded 2.10 p99.9 29.6
637 raw 3.38 graded 2.11 p99.9 29.8
638 raw 3.42 graded 2.04 p99.9 29.2
639 raw 3.36 graded 2.11 p99.9 29.9
640 raw 3.38 graded 2.11 p99.9 29.7
641 raw 3.38 graded 2.13 p99.9 30.0
642 raw 3.41 graded 2.04 p99.9 29.2
643 raw 3.36 graded 2.11 p99.9 29.5
644 raw 3.39 graded 2.13 p99.9 29.3
645 raw 3.39 graded 2.14 p99.9 29.7
646 raw 3.41 graded 2.06 p99.9 29.3
647 raw 3.37 graded 2.14 p99.9 29.6
648 raw 3.41 graded 2.15 p99.9 29.4
649 raw 3.41 graded 2.17 p99.9 29.8
650 raw 3.46 graded 2.12 p99.9 29.5
651 raw 3.40 graded 2.18 p99.9 29.8
652 raw 3.43 graded 2.18 p99.9 29.4
653 raw 3.44 graded 2.22 p99.9 30.0
654 raw 3.51 graded 2.22 p99.9 30.0
```
## air
```
air: chain = r14m + 418; grade fit [(0.993, -3.498), (0.9999, -3.479), (0.9971, -2.95)]
909 raw 4.39 graded 2.08 p99.9 16.4
910 raw 4.15 graded 2.14 p99.9 17.5
911 raw 4.18 graded 2.13 p99.9 17.1
912 raw 4.15 graded 2.14 p99.9 17.3
913 raw 4.35 graded 2.09 p99.9 16.5
914 raw 4.13 graded 2.16 p99.9 17.8
915 raw 4.20 graded 2.15 p99.9 17.7
916 raw 4.15 graded 2.15 p99.9 17.6
917 raw 4.34 graded 2.10 p99.9 16.6
918 raw 4.13 graded 2.16 p99.9 17.8
919 raw 4.19 graded 2.17 p99.9 17.9
920 raw 4.15 graded 2.16 p99.9 17.9
921 raw 4.33 graded 2.10 p99.9 17.0
922 raw 4.14 graded 2.18 p99.9 18.2
923 raw 4.22 graded 2.21 p99.9 18.3
924 raw 4.19 graded 2.22 p99.9 18.8
925 raw 4.34 graded 2.11 p99.9 16.7
926 raw 4.16 graded 2.18 p99.9 18.1
927 raw 4.22 graded 2.20 p99.9 18.2
928 raw 4.17 graded 2.18 p99.9 17.8
929 raw 4.35 graded 2.12 p99.9 17.0
930 raw 4.12 graded 2.16 p99.9 17.7
931 raw 4.18 graded 2.17 p99.9 17.8
932 raw 4.15 graded 2.18 p99.9 18.1
933 raw 4.35 graded 2.13 p99.9 16.9
934 raw 4.11 graded 2.17 p99.9 17.8
935 raw 4.17 graded 2.17 p99.9 17.9
936 raw 4.13 graded 2.18 p99.9 18.1
937 raw 4.33 graded 2.12 p99.9 16.9
938 raw 4.11 graded 2.17 p99.9 17.9
939 raw 4.17 graded 2.18 p99.9 17.9
940 raw 4.13 graded 2.19 p99.9 18.0
941 raw 4.32 graded 2.13 p99.9 16.9
942 raw 4.10 graded 2.17 p99.9 18.0
943 raw 4.16 graded 2.18 p99.9 17.9
944 raw 4.12 graded 2.18 p99.9 18.0
945 raw 4.32 graded 2.13 p99.9 17.1
946 raw 4.09 graded 2.17 p99.9 17.9
947 raw 4.16 graded 2.18 p99.9 17.9
948 raw 4.12 graded 2.19 p99.9 17.9
949 raw 4.32 graded 2.14 p99.9 17.1
950 raw 4.10 graded 2.18 p99.9 17.9
951 raw 4.16 graded 2.19 p99.9 17.9
952 raw 4.12 graded 2.19 p99.9 18.2
953 raw 4.32 graded 2.14 p99.9 16.9
954 raw 4.09 graded 2.19 p99.9 17.9
955 raw 4.16 graded 2.19 p99.9 17.8
956 raw 4.12 graded 2.20 p99.9 18.0
957 raw 4.32 graded 2.15 p99.9 17.1
958 raw 4.09 graded 2.19 p99.9 17.8
959 raw 4.16 graded 2.20 p99.9 17.7
960 raw 4.12 graded 2.21 p99.9 17.9
961 raw 4.32 graded 2.16 p99.9 16.9
962 raw 4.09 graded 2.20 p99.9 17.8
963 raw 4.16 graded 2.21 p99.9 17.8
964 raw 4.12 graded 2.22 p99.9 18.2
965 raw 4.32 graded 2.17 p99.9 17.2
966 raw 4.09 graded 2.21 p99.9 18.1
967 raw 4.16 graded 2.22 p99.9 17.9
968 raw 4.12 graded 2.23 p99.9 18.1
969 raw 4.32 graded 2.19 p99.9 17.2
970 raw 4.09 graded 2.24 p99.9 18.1
971 raw 4.16 graded 2.24 p99.9 18.0
972 raw 4.12 graded 2.24 p99.9 18.2
973 raw 4.33 graded 2.20 p99.9 17.5
974 raw 4.11 graded 2.26 p99.9 18.2
975 raw 4.17 graded 2.27 p99.9 18.3
976 raw 4.14 graded 2.27 p99.9 18.5
977 raw 4.34 graded 2.24 p99.9 17.8
978 raw 4.12 graded 2.29 p99.9 18.5
979 raw 4.19 graded 2.30 p99.9 18.5
980 raw 4.15 graded 2.31 p99.9 18.6
981 raw 4.35 graded 2.29 p99.9 18.0
982 raw 4.14 graded 2.34 p99.9 18.8
983 raw 4.24 graded 2.36 p99.9 19.1
984 raw 4.18 graded 2.38 p99.9 19.3
985 raw 4.36 graded 2.41 p99.9 19.5
986 raw 4.35 graded 2.47 p99.9 20.4
```
## m55
```
m55: chain = r14m + 479; grade fit [(0.9861, 0.636), (1.0001, -1.43), (0.9971, -1.136)]
1486 raw 2.10 graded 1.90 p99.9 15.3
1487 raw 2.08 graded 1.89 p99.9 15.3
1488 raw 2.13 graded 1.81 p99.9 15.1
1489 raw 2.08 graded 1.88 p99.9 15.0
1490 raw 2.11 graded 1.90 p99.9 15.3
1491 raw 2.08 graded 1.89 p99.9 15.2
1492 raw 2.13 graded 1.82 p99.9 15.1
1493 raw 2.09 graded 1.89 p99.9 15.1
1494 raw 2.12 graded 1.91 p99.9 15.4
1495 raw 2.10 graded 1.90 p99.9 15.2
1496 raw 2.14 graded 1.84 p99.9 15.2
1497 raw 2.09 graded 1.90 p99.9 15.0
1498 raw 2.13 graded 1.92 p99.9 15.3
1499 raw 2.11 graded 1.92 p99.9 15.3
1500 raw 2.16 graded 1.85 p99.9 15.1
1501 raw 2.11 graded 1.92 p99.9 15.1
1502 raw 2.15 graded 1.94 p99.9 15.3
1503 raw 2.13 graded 1.94 p99.9 15.3
1504 raw 2.18 graded 1.88 p99.9 15.2
1505 raw 2.16 graded 1.95 p99.9 15.2
1506 raw 2.29 graded 1.98 p99.9 15.6
1507 raw 4.99 graded 4.22 p99.9 65.5
1508 raw 4.09 graded 3.15 p99.9 33.1
1509 raw 3.13 graded 2.24 p99.9 16.3
1510 raw 3.17 graded 2.27 p99.9 16.2
1511 raw 3.12 graded 2.24 p99.9 16.1
1512 raw 3.28 graded 2.31 p99.9 16.0
1513 raw 3.12 graded 2.25 p99.9 16.0
1514 raw 3.19 graded 2.30 p99.9 16.3
1515 raw 3.14 graded 2.28 p99.9 16.2
1516 raw 3.30 graded 2.35 p99.9 16.2
1517 raw 3.17 graded 2.31 p99.9 16.3
1518 raw 3.26 graded 2.38 p99.9 16.6
1519 raw 3.21 graded 2.37 p99.9 16.6
1520 raw 3.35 graded 2.46 p99.9 17.0
```
## trunk (raw, before the grade in tools/grade-trunk.json)
```
trunk: render_r14h_s8 (dissolve as built, face = r14m f1944) vs r14m, frames 1945-1975
1945 mean 3.15 p99.9 17.0  meanrgb [-2.7  -2.01 -2.09]
1946 mean 3.13 p99.9 16.3  meanrgb [-2.92 -1.96 -2.32]
1947 mean 2.96 p99.9 15.3  meanrgb [-2.61 -1.84 -2.04]
1948 mean 2.96 p99.9 15.3  meanrgb [-2.77 -1.7  -2.19]
1949 mean 2.70 p99.9 14.7  meanrgb [-2.13 -1.58 -1.38]
1950 mean 2.68 p99.9 13.7  meanrgb [-2.45 -1.46 -1.72]
1951 mean 2.38 p99.9 12.7  meanrgb [-1.92 -1.27 -1.17]
1952 mean 2.31 p99.9 12.0  meanrgb [-1.9  -1.23 -1.34]
1953 mean 2.05 p99.9 11.3  meanrgb [-1.   -1.09 -0.56]
1954 mean 1.99 p99.9 10.3  meanrgb [-1.33 -1.09 -1.02]
1955 mean 1.76 p99.9 9.7  meanrgb [-0.77 -0.85 -0.57]
1956 mean 1.71 p99.9 9.7  meanrgb [-0.72 -0.59 -0.72]
1957 mean 1.62 p99.9 9.7  meanrgb [ 0.21 -0.15  0.22]
1958 mean 1.56 p99.9 10.3  meanrgb [-0.09  0.1  -0.12]
1959 mean 1.56 p99.9 11.0  meanrgb [0.49 0.45 0.58]
1960 mean 1.54 p99.9 11.7  meanrgb [0.67 0.59 0.47]
1961 mean 1.68 p99.9 11.3  meanrgb [1.48 0.73 1.2 ]
1962 mean 1.69 p99.9 12.7  meanrgb [1.16 0.77 0.8 ]
1963 mean 1.84 p99.9 13.0  meanrgb [1.71 1.03 1.09]
1964 mean 1.87 p99.9 13.3  meanrgb [1.78 1.1  0.96]
1965 mean 1.94 p99.9 13.0  meanrgb [2.1  1.19 1.34]
1966 mean 1.92 p99.9 13.7  meanrgb [1.93 1.14 1.14]
1967 mean 1.99 p99.9 14.0  meanrgb [1.97 1.19 1.09]
1968 mean 1.97 p99.9 14.0  meanrgb [1.92 1.16 1.06]
1969 mean 1.99 p99.9 13.7  meanrgb [2.14 1.23 1.27]
1970 mean 2.04 p99.9 14.3  meanrgb [1.99 1.17 1.12]
1971 mean 1.99 p99.9 14.3  meanrgb [1.88 1.14 1.  ]
1972 mean 2.00 p99.9 14.0  meanrgb [2.07 1.21 1.2 ]
1973 mean 1.96 p99.9 14.0  meanrgb [1.9  1.15 0.99]
1974 mean 1.94 p99.9 13.7  meanrgb [1.91 1.17 1.01]
1975 mean 1.92 p99.9 13.7  meanrgb [1.88 1.15 0.96]
```
