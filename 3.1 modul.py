'''Множество'''

# l = [2,3,2,3]
# st = set(l)
# print(st)

# st = {22,33,44}
# st.add(100)
# st.update({1, 2, 3})
# n = st.pop()
# print(n)
# st.remove(2)
# st.discard(1)
# print (st)

# st1 = {1,2,33}
# st2 = {1,2,44}
#
# res = st1.union(st2)
# res = st1 | st2
#
# res = st1.intersection(st2)
#
# res = st1.difference(st2)
# res = st2 - st1
#
# res = st1.symmetric_difference(st2)
# res = st1 ^ st2
# print(res)
#
# st3 = {1,2}
# print = st1.issuperset(st3)
# print = st1.issuperset(st2)

"""datetime"""

from datetime import datetime,date,time,timedelta
d = date(2025,12,31)
print(d,type(d))
t = time (12, 10,4)
print(t,type(t))
dt = datetime.combine(d,t)
print(dt,type (dt))
print(date.today().year)
print(date.today().day)
print(date.today().month)

dtn = datetime.now()
print (dtn)
# dtm = datetime.utcnow()
# print (dtm)

print (dtn.strftime('%A %d %B %y  %I:%M %p '))
print (dtn.strftime(' %d %m %Y  %H:%M '))
print (dtn.strftime(' %d %m %Y  %X '))

tp = dtn.timetuple()
# for i in tp:
#     print (i)
calend = dtn.isocalendar()
for i in calend:
    print (i)
print(dtn.weekday())
print(dtn.isoweekday())


"""Кол-во дней до ДР"""
BD = input('Введите дату рождения (дд.мм.гггг): ')
BD = datetime.strptime(BD, '%d.%m.%Y').date()
print(BD)
year_ = date.today().year
dn = date.today()
BDY = BD.replace(year=year_)
if BD > BDY :
    BDY = BD.replace(year=year_+1)
cnt_d = BDY - dn
print(cnt_d.days)

