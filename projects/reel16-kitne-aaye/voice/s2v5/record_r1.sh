# Scene 2 v5 "Teen shaamein", round 1. Papa's two lines in separate requests, Beta with and without Papa's line before. Refuses to overwrite.
t() { python3 take.py "$@"; }
t papa-a1 0.0 "PAPA|[warmly] Aur, taiyaari kaisi chal rahi hai?"
t papa-a2 0.5 "PAPA|[warmly] Aur, taiyaari kaisi chal rahi hai?"
t papa-a3 0.0 "PAPA|[warmly, a little out of breath] Aur, taiyaari kaisi chal rahi hai?"
t papa-b1 0.0 "PAPA|[warmly, quickly] Aur, taiyaari?"
t papa-b2 0.5 "PAPA|[warmly, quickly] Aur, taiyaari?"
t papa-b3 0.0 "PAPA|[warmly, in passing] Aur, taiyaari?"
t beta-1 0.0 "PAPA|[warmly] Aur, taiyaari kaisi chal rahi hai?" "BETA|[casually] Badhiya, Papa."
t beta-2 0.5 "PAPA|[warmly] Aur, taiyaari kaisi chal rahi hai?" "BETA|[casually] Badhiya, Papa."
t beta-3 0.0 "BETA|[casually] Badhiya, Papa."
t beta-4 0.5 "BETA|[casually] Badhiya, Papa."
# Round 1b: in all four Beta takes "Papa" rises at its end (about +6 semitones), and Papa's short line rises like a real question.
# A [pause] after the line gave falling ends in scene 1 (r3); a full stop instead of "?" for "hardly a question". Words unchanged.
t beta-5 0.0 "BETA|[casually] Badhiya, Papa. [pause]"
t beta-6 0.5 "BETA|[casually] Badhiya, Papa. [pause]"
t papa-b4 0.0 "PAPA|[warmly, quickly] Aur, taiyaari. [pause]"
