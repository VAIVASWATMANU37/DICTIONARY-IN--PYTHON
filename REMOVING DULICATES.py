NHRA_CONTESTENTS={
    'C1':{'NAME':['HOONIGAN_CHEVY_BEL_AIR'],
          'FORCED_INDUCTION':['SUPERCHARGED'],
          'TIRE_SUPPLIER':['PIRELLI'],
          'ENGINE_TYPE':['V10']},
    'C2':{'NAME':['HOONICORN_V2'],
          'FORCED_INDUCTION':['TURBOCHARGED'],
          'TIRE_SUPPLIER':['TOYO_TIRES'],
          'ENGINE_TYPE':['V8']},
    'C3':{'NAME':['MADMIKE_P1'],
          'FORCED_INDUCTION':['TWINCHARGED'],
          'TIRE_SUPPLIER':['YOKOHAMA'],
          'ENGINE_TYPE':['ROTARY(4_ROTOR)']},
    'C2':{'NAME':['HOONICORN_V2'],
          'FORCED_INDUCTION':['TURBOCHARGED'],
          'TIRE_SUPPLIER':['TOYO_TIRES'],
          'ENGINE_TYPE':['V8']}
}
R={}
for key,value in NHRA_CONTESTENTS.items():
    if value not in R.values():
        R[key]=value
print(R)