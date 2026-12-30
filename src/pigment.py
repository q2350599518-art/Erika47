"""Printing inks. Indices 0..6 deliberately preserve the first edition's model materials."""
from pathlib import Path
import json
SWATCHES = [
    ('K','墨黑','171613'),('W','暖象牙纸','F2E7CC'),('R','中国朱红','C73525'),
    ('B','工业群青','23496C'),('D','深炭黑','242322'),('L','浅铁灰','C8C1AC'),
    ('A','工业深红','942B21'),('PAPER','复古米白','E8D9B9'),('GRAY','工业灰','77756C'),
    ('GOLD','暗金','BC9149'),('HONEY','浅金','D4B36E'),('WINE','暗红','70221D'),
    ('FIRE','高光红','DF402B'),('NAVY','深海军蓝','18344F'),('COBALT','钢蓝','416D91'),
    ('SLATE','灰蓝','71899B'),('ICE','冷白高光','E1EBEA'),('CREAM','炉芯','FFF5D1'),
    ('MELT','钢水','F58D33'),('CNSTAR','旗星','F5C74D'),('SOOT','切黑','000000'),
    ('CAST','铁渣','403D37'),('TINT','纸上阴影','D7C9A8'),('SMOKE','银蓝','ACBBBA'),
    ('BLEED','美国旗红','AC3A31'),('WHITE','原色贴花','FFFFFF')]
path=Path(__file__).resolve().parents[1]/'data'/'palette.json'
if path.is_file():
    swatches=json.loads(path.read_text('utf-8-sig'))
    assert [s[0] for s in SWATCHES]==[s[0] for s in swatches], 'Palette keys have changed order'
    SWATCHES=swatches
elif __name__=='__main__':path.write_text(json.dumps(SWATCHES,ensure_ascii=False,indent=2),'utf-8')
for i,(key,title,hexcolor) in enumerate(SWATCHES):globals()[key]=i
colors=[c[-1] for c in SWATCHES]
PAINT=tuple(c[1] for c in SWATCHES)

