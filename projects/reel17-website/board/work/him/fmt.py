FORMAT=["STABLE FORMAT v1. One entry per reel frame, frames[0] to frames[683], 30 fps.",
"Canvas: 1080 x 1920, the same space as board/work/plate-room.png at room push 1.00.",
"Each frame: f (frame number), pose (label only), him {x, y, scale, pivot}, room_push (my suggestion for the room, yours to change), layers (list, draw in this order, first = lowest).",
"Each layer: file (relative to this json, PNG with straight alpha), x, y (top left corner in the canvas), scale (of that PNG, normally 1), opacity (normally 1).",
"Draw: composite all layers of the frame into one transparent 1080 x 1920 picture, then place that picture on the screen: screen = pivot + (p - pivot) * him.scale + (him.x, him.y).",
"him is separate from the room: do NOT enlarge him with room_push after frame 118. If you change room_push while he shows the page, use him.x = (push - 1) * 486 so his hair stays off the screen.",
"Frames 0 to 118 (from behind): he belongs to the room, so move, scale and crop him together with the plate.",
"Nothing here contains the room. Rain, light and the screen glow go behind or over him in the build.",
"status: draft = still keys only, timing right, art not final. final = play it as it is."]
