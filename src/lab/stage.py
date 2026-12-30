"""Independent finale stage. Metres, RH, Y up. Positive Z is the house."""
from forge import *
FPS=60
FRAMES=1090
IN_POINT=170.17
DURATION=FRAMES/FPS
CORE={-1:(-14.4,3.55,7.35),1:(14.4,3.55,7.35)}
LOCK={-1:5.84,1:2.62}
# Projection targets define the stepped steel skyline for the final 43.8 degree camera.
# key, projected offset, screen height, beam Z, width, height, start, finish
# Keep the original twelve tower positions for the early chip shots and close-ups.
DECK_MARKS=[
 ('deepseek',-.064,.273,-28,.088,.142,11.52,12.82),
 ('kimi',-.148,.207,-24,.061,.109,9.36,10.56),
 ('qwen',-.222,.164,-19,.068,.124,7.89,8.995),
 ('glm',-.291,.191,-15,.061,.119,6.76,7.327),
 ('doubao',-.363,.242,-12,.063,.112,6.40,7.41),
 ('minimax',-.437,.274,-9,.066,.105,6.22,7.33),
 ('chatgpt',.064,.278,-28,.089,.140,10.35,11.83),
 ('grok',.148,.254,-24,.064,.113,8.75,9.8),
 ('gemini',.222,.197,-19,.068,.127,7.79,8.236),
 ('claude',.291,.152,-15,.063,.120,5.925,6.97),
 ('llama_icon',.363,.196,-12,.066,.124,5.75,6.9),
 ('copilot',.437,.239,-9,.065,.113,5.86,6.79)]
def position(x,y,z,w,h,start,end):
    a=(.5-y)*.803
    dy=(a*.978-.208)*(47-z)/(.978+a*.208)
    depth=.978*(47-z)-.208*dy
    return (x*depth*1.428,19+dy,z,w*depth*1.428,h*depth*.803,start,end)
DECK_SLOTS={k:position(*params) for k,*params in DECK_MARKS}
# Programme frames 8174 and 8205 converted through the local retime curve.
# The two dies meet at 80 percent travel on frame 8189 (136.4833 s).
PAIR=('hunyuan','nova')
PAIR_IN,PAIR_OUT=7.3562172,7.9337354
PAIR_START=7.321
PAIR_STOP=PAIR_START+(7.61-PAIR_START)/.8
# Seven stepped towers per side. The four inner seats remain in the same places
# in the macro and wide sets, so the continuous pullback has no parallax jump.
MARKS=[
 ('deepseek',-.064,.273,-28,.088,.142,11.52,12.82),
 ('kimi',-.148,.207,-24,.061,.109,9.36,10.56),
 ('qwen',-.211,.118,-20,.0625,.116,7.89,8.995),
 ('hunyuan',-.276,.135,-17,.054,.102,PAIR_START,PAIR_STOP),
 ('glm',-.335,.182,-14,.058,.11,6.76,7.327),
 ('doubao',-.381,.262,-11,.0595,.110,6.40,7.41),
 ('minimax',-.449,.288,-8,.0595,.105,6.22,7.33),
 ('chatgpt',.064,.278,-28,.089,.140,10.35,11.83),
 ('grok',.148,.254,-24,.064,.113,8.75,9.8),
 ('gemini',.211,.179,-20,.063,.119,7.79,8.236),
 ('nova',.271,.121,-17,.055,.106,PAIR_START,PAIR_STOP),
 ('claude',.332,.145,-14,.061,.118,5.925,6.97),
 ('llama_icon',.39,.207,-11,.061,.112,5.75,6.9),
 ('copilot',.449,.282,-8,.062,.111,5.86,6.79)]
SLOTS={k:position(*params) for k,*params in MARKS}
