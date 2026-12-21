import cv2,sys
S='/private/tmp/claude-501/s/297108560245/scratchpad/'; D='work-s4/out/'; R=420
def f(n,x,y,w): return cv2.resize(cv2.imread(D+n+'.png')[y:y+w,x:x+w],(R,R),interpolation=cv2.INTER_CUBIC)
rows={'e2':[[('S4-2-seated',170,520,240),('S4-2-tip1',210,600,240),('S4-2-tip2',240,680,240),('S4-2-held',240,680,240),('S4-2-sink1',240,700,240),('S4-2-key',240,700,240)]],
'e4':[[('S4-4-'+k,120,560,240) for k in ('aa-look','o-look','ee-look','slip1','slip2','blink-look')]],
'e5':[[('S4-4-straight',120,560,240),('S4-4-rise',140,640,300),('S4-1-sit',430,630,200),('S4-1-sit',430,630,200)]],
'e1':[[('S4-1-'+k,370,270,200) for k in ('ask','away','aa','o','ee','eased')]],
'e3':[[('S4-3-'+k,220,330,430) for k in ('key','blink','eyesup','stop','press','pressdown')],[('S4-3-'+k,200,320,430) for k in ('off','off-rest','off-aa','off-ee','off-half','off-blink')]]}
cv2.imwrite(S+'zoom.png',cv2.vconcat([cv2.hconcat([f(*a) for a in r]) for k in sys.argv[1:] for r in rows[k]]))
