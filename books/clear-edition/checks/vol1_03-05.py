from vol1_ch3_ch4_tools import *
none=lambda e:sol(e)==S.EmptySet
run('03-05',ex={14:none('4(x+1)=4x+7'),15:sol('2(3x-4)=6x-8')==S.Complexes,16:none('3x+5-x=2(x+1)') and none('2x+5=2x+2')},
  pr={15:sol('3(x+2)=3x+6')==S.Complexes,16:none('5x-2=5(x+1)')})
