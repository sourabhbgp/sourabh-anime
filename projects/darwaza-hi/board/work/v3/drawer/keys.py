import sys; sys.path.insert(0,'projects/darwaza-hi/board/work/v3/drawer')
from common import *
DC=f"{F}/S0-hall-doorcorner.png"
jobs=[
 J("H-00a","HK",[f"{F}/H-01a.png",OLD],"Image 1 = the approved table shot at this camera (set, light, her face and clothes); this frame is a closer, longer-lens redraw of it. Image 2 = her sheet."),
 J("H-05a","HK",[DC,OLD,f"{F}/H-02a.png"],"Image 1 = THE PLATE: keep every line of it in place (door, frame, chime box, wall, key hook, switch plate, chappals, shelf edge, tiles, the box, the light). Image 2 = her sheet. Image 3 = her run, clothes and light."),
 J("H-06a","HK",[DC,f"{F}/S2-09b.png",OLD],"Image 1 = the door wall from low at present-day dusk (the wall, peeled patch, door frame, light). Image 2 = the same door wall in another time (for the left door frame, key hook and switch plate shapes only; ignore its light and the woman). Image 3 = her sheet."),
 J("H-07","HK",[DC,OLD],"Image 1 = THE PLATE: keep every line of it in place (door, frame, chime box, wall, key hook, switch plate, chappals, shelf edge, tiles, light); only the changes listed. Image 2 = her sheet.","The box from the plate is the one now tipped by her knees: it is no longer standing in front of the door."),
 J("S3-A1a","S3A",[f"{F}/S0-hall-evening.png",f"{F}/S2-05.png",OLD],"Image 1 = THE PLATE: the master, keep its camera, lens, framing and every object in place; state edit only. Image 2 = her place at the table seen from this camera (another time; for her place only). Image 3 = her sheet."),
 J("S3-A2a","S3A",[f"{F}/H-02a.png",f"{F}/S0-hall-evening.png",OLD],"Image 1 = the low view from behind her chair up the hall (the line, the hall, the door); raise the camera to her shoulder height on this same line. Image 2 = the master (the room, the stack, the dusk state). Image 3 = her sheet (from behind)."),
 J("S3-A3a","S3A",[DC,OLD],"Image 1 = THE PLATE: keep its low camera, door, left frame, chime box, wall, key hook, switch plate, shelf edge and tiles in place; relight to night and open the door. Image 2 = her sheet (her saree, shawl fringe).","The box from the plate is now the box being pushed in over the sill (it is not standing on the tiles)."),
 J("S3-03a","S3B1",[f"{F}/H-01a.png",OLD],"Image 1 = THE PLATE for camera, table, lamp, chair, sweater shoulder and room, and her face and hair. Image 2 = her sheet."),
 J("S3-04c","S3B2",[f"{W}/S3B2/his-place-crop.png",OLD],"Image 1 = THE PLATE: the crop of the table shot at his place (the sweater's knit shoulder at the left, the table top); redraw it sharp at full detail as this insert, his place BARE (no plate, no glass, no katori). Image 2 = her sheet (her hands and bangles)."),
 J("S3-04a","S3B2",[f"{W}/S3B2/his-place-crop.png",OLD],"Image 1 = THE PLATE: the crop of the table shot at his place; redraw it sharp at full detail as this insert. Image 2 = her sheet (her hands and bangles)."),
 J("S3-05a","S3B2",[f"{F}/H-01a.png",OLD],"Image 1 = THE PLATE: keep its camera, framing, table, two plates, pots, phone, sweater shoulder, lamp and room exactly; redraw her head and body on the same spot and size. Image 2 = her sheet."),
 J("S3-06","S3B2",[f"{F}/S2-02.png",f"{F}/S0-hall-evening.png"],"Image 1 = THE PLATE: this exact crop (the chime box, its wire, the top of the door frame) in the same place and size; state edit to the present. Image 2 = the hall in the present state (for the state and light)."),
]
dump(jobs,"jobs-keys.json")
