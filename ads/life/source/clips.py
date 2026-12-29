R='/home/user/amosthemathguy-lifestem-academy/ads/longform/clips/'
D='/tmp/claude-0/s/974853094406/scratchpad/life/'
SRC={'ap':D+'talks/apathy.mp4','f01':D+'drv/f01.mp4','f02':D+'drv/f02.mp4','f03':D+'drv/f03.mp4','f04':D+'drv/f04.mp4',
'L01':R+'LIFE-01_ai_continuing_education.mp4','L03':R+'LIFE-03_average_is_not_enough.mp4','L04':R+'LIFE-04_five_question_audit.mp4','L05':R+'LIFE-05_what_is_school_for.mp4','L06':R+'LIFE-06_negative_roi.mp4','L07':R+'LIFE-07_never_let_a_test_define_you.mp4'}
# id, headline (*yellow*), segments (source, from, to, face centre x)
C=[
('01_how_do_you_want_to_live','How do *you* want to live?',[('f01',1.98,21.95,525)]),
('02_every_hour_a_job','Give every hour *a job*',[('ap',11.95,20.35,870),('ap',56.0,61.93,960)]),
('03_only_24_hours','You only have *24 hours*',[('ap',83.62,87.3,960),('ap',161.2,166.25,960),('ap',166.8,173.3,960)]),
('04_score_your_week','Score your *own week*',[('ap',303.3,307.1,1090),('ap',311.1,317.15,1090),('ap',341.45,345.45,1090),('ap',351.0,358.25,1120)]),
('05_no_off_season','Learning has no *off-season*',[('ap',178.3,185.75,950),('ap',195.95,214.25,1000)]),
('06_what_is_in_your_hands','What have you been *given?*',[('ap',226.25,241.4,1085),('ap',250.5,261.6,1085)]),
('07_apathy','Do not let *apathy* win',[('ap',413.4,430.45,1130),('ap',400.55,402.42,1110)]),
('08_better_friends','Friends who make you *better*',[('ap',461.2,471.75,1110),('ap',472.2,480.95,1140)]),
('09_too_much_play','Rest is good. *Too much* is not.',[('ap',481.85,499.6,1165)]),
('10_redeem_the_time','Make the most of *your time*',[('ap',502.65,513.58,1140),('ap',520.6,522.35,1080)]),
('11_too_many_distractions','What is taking *your time?*',[('ap',267.25,271.85,1085),('ap',273.15,281.98,1085)]),
('12_leave_some_space','Leave some *space* in your day',[('ap',367.9,382.72,1100),('ap',384.85,386.35,1120)]),
('13_a_test_score','A test score is not *the end*',[('L07',34.2,43.9,0),('L07',57.66,60.7,0),('L07',67.35,71.25,0)]),
('14_not_overnight','Nobody gets good *overnight*',[('L07',109.25,113.85,0),('L07',122.2,136.65,0),('L07',159.05,165.05,0)]),
('15_i_will_get_this','Say it: *I will get this*',[('L07',202.66,214.4,0)]),
('16_not_the_time_to_sleep','This is *not* the time to sleep',[('L06',89.72,103.7,0)]),
('17_beyond_the_grade','What will you do with *what you know?*',[('L06',105.27,108.16,0),('L06',111.25,116.95,0),('L06',122.15,129.95,0)]),
('18_be_a_builder','Be a thinker *and a builder*',[('L04',204.45,213.55,0),('L05',198.86,204.4,0)]),
('19_learn_how_to_learn','Learn *how to learn*',[('L03',183.55,196.8,0)]),
('20_one_ai_question','One question about AI, *every week*',[('L01',47.3,55.2,0),('L01',60.35,63.75,0)]),
('21_all_of_the_above','Learn *all* of the above',[('L06',74.95,89.3,0)]),
('22_smart_and_kind','Smart *and kind*',[('f02',3.7,26.45,525)]),
('23_only_one_life','Only *one life*',[('f03',6.45,20.98,525)]),
('24_number_your_days','How will you *serve?*',[('f04',0,5.65,525),('f04',8.75,24.05,525)]),
]
# caption fixes: (source, word start) -> text ('' joins into the word before)
FIX={('ap',19.38):'budgeting',('ap',19.64):'',('ap',20.04):'time?',('ap',305.12):'Google',('ap',305.42):'Sheet',('ap',342.22):'represents',
('ap',228.16):'God',('ap',240.34):'God',('ap',279.16):'God',('ap',214.02):'God',('ap',373.62):'6:30',('ap',373.86):'',('ap',374.52):"o'clock",('ap',374.94):'',('ap',415.88):'apathy.',
('ap',423.4):'',('ap',423.0):'',('ap',423.58):"you're not",('ap',423.74):'',('f03',6.9):'C. T.',('f03',7.2):'Studd:',('f03',9.52):"what's",('f03',8.46):"'twill",('f03',8.58):'',('f04',20.1):'Euler',
('L07',37.84):'',('L07',131.22):'2008',('L07',133.0):"gonna",('L05',202.6):'solutions',('L07',113.54):'life.',('L07',159.08):'Mathematicians',('L07',116.94):'',
('ap',502.68):'Ephesians',('ap',507.68):'5:16.',('ap',507.92):'',('ap',504.98):'time',('ap',461.22):'',('ap',461.66):'Part',('L06',107.0):'WAEC',('ap',417.46):'',('ap',254.38):'',('f03',9.02):'past.',('ap',388.32):'talking',('L07',130.04):'2007.',('L07',43.7):'',('L06',108.14):''}
