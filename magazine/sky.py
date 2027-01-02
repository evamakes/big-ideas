"""Planet facts for the horoscope page, Sydney time: python3 sky.py 2027-01-09"""
import sys,math,datetime as dt
from zoneinfo import ZoneInfo
import ephem
S='Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split()
start=dt.datetime.fromisoformat(sys.argv[1]).replace(tzinfo=ZoneInfo('Australia/Sydney')).astimezone(dt.timezone.utc).replace(tzinfo=None)
end=start+dt.timedelta(days=7)
def lon(n,t): b=getattr(ephem,n)();b.compute(t,epoch=ephem.Date(t));return math.degrees(ephem.Ecliptic(b,epoch=ephem.Date(t)).lon)
syd=lambda t:t.replace(tzinfo=dt.timezone.utc).astimezone(ZoneInfo('Australia/Sydney')).strftime('%a %d %b %I:%M %p')
step=dt.timedelta(minutes=30);move=lambda n,t:(lon(n,t+step)-lon(n,t)+180)%360-180
for n in 'Sun Mercury Venus Mars Jupiter Saturn Uranus Neptune Pluto'.split():
    x=lon(n,start);print(f'{n:8} {x%30:4.1f} {S[int(x//30)]}',"(retrograde)" if move(n,start)<0 else '')
    t=start
    while t<end:
        a,b=lon(n,t),lon(n,t+step)
        if int(a//30)!=int(b//30): print('   enters',S[int(b//30)],syd(t))
        if move(n,t)*move(n,t+step)<0: print('   turns','retrograde' if move(n,t)>0 else 'direct',syd(t))
        t+=step
for name,f in(('New moon',ephem.next_new_moon),('First quarter',ephem.next_first_quarter_moon),('Full moon',ephem.next_full_moon),('Last quarter',ephem.next_last_quarter_moon)):
    t=f(start).datetime()
    if t<end: print(name,'in',S[int(lon('Moon',t)//30)],syd(t))
