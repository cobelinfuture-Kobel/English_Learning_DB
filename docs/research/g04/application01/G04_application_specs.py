"""Model-authored bounded teaching probes; not a curriculum or independent evidence.
Two scenario variants reuse the same documented knowledge selection. The build
must retrieve and validate that selection before any item is materialized.
"""
# Each case: core nodes, extension nodes, selected lexical probes (lemma, POS substring),
# exact existing safe chunk IDs, target checks, two original contexts with Q/A and contrast.
CASES=[
 dict(id='P01',title='School: BE and reference',core=['F01F02-BE_AGREE','F01F02-BE_NP_SUBJECT','F13F14-SUB_ROLE'],extension=['F17F18-BE_ADJ','F25F26-IN_PLACE','F01F02-BE_WH_LOCATION','EGP-778'],lex=[('school','noun'),('friend','noun')],chunks=[],target='Plural coordinated subject, they/are, location vs adjective complement; retain subject agreement.',variants=[
 ['Tom and Ben','the park','happy','Tom and Ben are friends.','Tom and Ben are friends. They are in the park. They are happy.','Where are Tom and Ben?','In the park.','They are in the park.','They are happy.','They is happy.','They are happy.'],
 ['Mia and Lucy','the classroom','tired','Mia and Lucy are friends.','Mia and Lucy are friends. They are in the classroom. They are tired.','Where are Mia and Lucy?','In the classroom.','They are in the classroom.','They are tired.','They is tired.','They are tired.']]),
 dict(id='P02',title='Habit and action now',core=['F01F02-PS_AGREE','F01F02-PS_HABIT','F01F02-PS_FREQ'],extension=['F01F02-PC_AFF_FORM','F01F02-PC_IN_PROGRESS','F21F22-FREQ_MAIN','F00-SVO'],lex=[('book','noun'),('read','verb')],chunks=['SAFE_CHUNK_002002'],target='Third-person habitual lexical verb vs present BE plus -ing; distinguish habitual time and current event.',variants=[
 ['Ben','books','a comic','Ben often reads books in the morning.','Ben often reads books in the morning. Look! He is reading a comic now.','What is Ben reading now?','A comic.','He is reading a comic now.','He often reads books in the morning.','He is read a comic now.','He is reading a comic now.'],
 ['Mia','books','a story','Mia often reads books in the morning.','Mia often reads books in the morning. Look! She is reading a story now.','What is Mia reading now?','A story.','She is reading a story now.','She often reads books in the morning.','She is read a story now.','She is reading a story now.']]),
 dict(id='P03',title='Past event and background',core=['F03F04-PAST_EVENT','F03F04-PAST_BE_AGREE','F03F04-PAST_PROGRESS_FORM'],extension=['F03F04-PAST_ASPECT_CONTRAST','F03F04-PAST_WHEN','EGP-847'],lex=[('door','noun'),('book','noun')],chunks=[],target='Past background vs event; was/were and -ing; just as a limited mid-position example, not exhaustive.',variants=[
 ['Ben','reading','Mum came in','Ben was just reading a book.','Ben was just reading a book when Mum came in. He closed the book.','What was Ben doing when Mum came in?','Reading a book.','He was just reading a book.','Mum came in.','He was just read a book.','He was just reading a book.'],
 ['Mia','drawing','Dad came in','Mia was just drawing a picture.','Mia was just drawing a picture when Dad came in. She put down her pen.','What was Mia doing when Dad came in?','Drawing a picture.','She was just drawing a picture.','Dad came in.','She was just draw a picture.','She was just drawing a picture.']]),
 dict(id='P04',title='Homework completion',core=['F03F04-PERF_FORM','F03F04-PERF_RESULT'],extension=['F03F04-PERF_YET_NEG','F03F04-PERF_ALREADY','F21F22-STILL_CONT','F21F22-STILL_YET_CON','F09F10-SHORT_RESPONSE'],lex=[('homework','noun'),('finish','verb')],chunks=[],target='Completed vs not completed vs ongoing; not yet does not entail ongoing unless separately stated.',variants=[
 ['Ben','homework','Mia','Ben has already finished his homework.','Ben has already finished his homework. Mia has not finished hers yet. She is still writing.','Has Ben finished his homework?','Yes, he has.','Ben has already finished his homework.','Mia has not finished hers yet.','Ben has already finish his homework.','Ben has already finished his homework.'],
 ['Lucy','homework','Tom','Lucy has already finished her homework.','Lucy has already finished her homework. Tom has not finished his yet. He is still writing.','Has Lucy finished her homework?','Yes, she has.','Lucy has already finished her homework.','Tom has not finished his yet.','Lucy has already finish her homework.','Lucy has already finished her homework.']]),
 dict(id='P05',title='Plans and passive event',core=['F01F02-BE_AGREE','F05F06-PASS_PAST'],extension=['F05F06-GOING_TO','F05F06-WILL_FORM','F07F08-THERE_FUT','F25F26-ON_DATE'],lex=[('school','noun'),('open','verb')],chunks=[],target='Past passive vs future plan; future existence is a prediction, not proof of occurrence.',variants=[
 ['school','Monday','visit','The school was opened in 2010.','The school was opened in 2010. We are going to visit it on Monday. There will be a tour.','When are we going to visit the school?','On Monday.','We are going to visit it on Monday.','There will be a tour.','We are going visit it on Monday.','We are going to visit it on Monday.'],
 ['library','Friday','visit','The library was opened in 2015.','The library was opened in 2015. We are going to visit it on Friday. There will be a tour.','When are we going to visit the library?','On Friday.','We are going to visit it on Friday.','There will be a tour.','We are going visit it on Friday.','We are going to visit it on Friday.']]),
 dict(id='P06',title='Shopping and quantity',core=['F13F14-SOME_COUNT','F15F16-SOME_ANY','F17F18-HOW_QUANT'],extension=['F15F16-SOME_REQUEST','F07F08-CAN_HAVE','F17F18-MANY_N','F11F12-HAVE_CONSUME'],lex=[('apple','noun'),('water','noun')],chunks=['SAFE_CHUNK_002105'],target='Countable plural vs mass nouns; request some, negative any, how many; not absolute polarity rule.',variants=[
 ['apples','water','two','We have some apples.','We have some apples, but we do not have any water. Can I have some water? There are two apples on the table.','How many apples are on the table?','Two.','There are two apples on the table.','Can I have some water?','How much apples are on the table?','How many apples are on the table?'],
 ['books','water','three','We have some books.','We have some books, but we do not have any water. Can I have some water? There are three books on the table.','How many books are on the table?','Three.','There are three books on the table.','Can I have some water?','How much books are on the table?','How many books are on the table?']]),
 dict(id='P07',title='Choosing a bag',core=['F13F14-ARTICLE_INDEF','F15F16-ARTICLE_ANAPHORA','F17F18-ATTR_ADJ'],extension=['F19F20-THAN','F19F20-ENOUGH_ADJ','F19F20-TOO_ADJ','F15F16-ONE_ADJ'],lex=[('bag','noun'),('big','adjective')],chunks=[],target='Referent reuse, comparative direction and explicit suitability threshold (fit all books).',variants=[
 ['red','blue','books','I have a red bag and a blue bag.','I have a red bag and a blue bag. The red bag is bigger than the blue one. All my books fit in the red bag. The blue one is too small.','Which bag is big enough for all the books?','The red bag.','The red bag is bigger than the blue one.','The blue one is too small.','The red bag is more bigger than the blue one.','The red bag is bigger than the blue one.'],
 ['green','black','books','I have a green bag and a black bag.','I have a green bag and a black bag. The green bag is bigger than the black one. All my books fit in the green bag. The black one is too small.','Which bag is big enough for all the books?','The green bag.','The green bag is bigger than the black one.','The black one is too small.','The green bag is more bigger than the black one.','The green bag is bigger than the black one.']]),
 dict(id='P08',title='Giving a book and a condition',core=['F13F14-OBJ_REF','F21F22-DITRANS','F21F22-TRANSFER_LEX'],extension=['F21F22-TRANSFER_TO','F13F14-GIVE_REF','F23F24-IF_FUTURE','F23F24-REL_SUBJ_WHO','F27F28-RETURN'],lex=[('book','noun'),('give','verb')],chunks=[],target='Recipient and theme; object pronoun reference; subject relative who retained; conditional not guaranteed.',variants=[
 ['Mia','Ben','book','Mia gave Ben a book.','Mia gave Ben a book. Ben is a friend who likes reading. If he finishes the book today, he will give it back to Mia tomorrow.','Who gave Ben a book?','Mia.','Mia gave Ben a book.','If he finishes the book today, he will give it back to Mia tomorrow.','Ben is a friend likes reading.','Ben is a friend who likes reading.'],
 ['Tom','Lucy','book','Tom gave Lucy a book.','Tom gave Lucy a book. Lucy is a friend who likes reading. If she finishes the book today, she will give it back to Tom tomorrow.','Who gave Lucy a book?','Tom.','Tom gave Lucy a book.','If she finishes the book today, she will give it back to Tom tomorrow.','Lucy is a friend likes reading.','Lucy is a friend who likes reading.']]),
 dict(id='P09',title='Route and time',core=['F07F08-IMP_BASE','F25F26-TO_PLACE','F25F26-NEAR'],extension=['F25F26-ALONG','F25F26-PAST','F25F26-AT_TIME','F09F10-TRAVEL_TIME','EGP-981'],lex=[('school','noun'),('door','noun')],chunks=['SAFE_CHUNK_000149'],target='Directions with imperative vs explicit-you present simple; next to location; travel duration distinct from event time.',variants=[
 ['school','bank','library','The library is next to the school.','The library is next to the school. Walk along this road and go past the bank. You turn left at the school. It takes five minutes to walk there.','How long does it take to walk there?','Five minutes.','It takes five minutes to walk there.','Walk along this road and go past the bank.','You turns left at the school.','You turn left at the school.'],
 ['library','park','shop','The shop is next to the library.','The shop is next to the library. Walk along this road and go past the park. You turn left at the library. It takes ten minutes to walk there.','How long does it take to walk there?','Ten minutes.','It takes ten minutes to walk there.','Walk along this road and go past the park.','You turns left at the library.','You turn left at the library.']]),
 dict(id='P10',title='Coat and action sequence',core=['F27F28-NOUNORDER','F13F14-OBJ_REF','F11F12-VERB_TO'],extension=['F27F28-PRONORDER','F23F24-TIME_IMP','F25F26-TIME_CLAUSE','F23F24-BECAUSE','EGP-1179'],lex=[('coat','noun'),('door','noun')],chunks=['SAFE_CHUNK_003030'],target='Separable particle pronoun position; before/after time sequence; distinguish cause from sequence.',variants=[
 ['Ben','coat','cold','Ben wants to go outside.','Ben wants to go outside. Put on your coat before you go out. It is cold outside, so Ben puts it on. He takes it off after he comes home.','What does Ben take off after he comes home?','His coat.','He takes it off after he comes home.','Ben wants to go outside.','He puts on it.','He puts it on.'],
 ['Mia','coat','cold','Mia wants to go outside.','Mia wants to go outside. Put on your coat before you go out. It is cold outside, so Mia puts it on. She takes it off after she comes home.','What does Mia take off after she comes home?','Her coat.','She takes it off after she comes home.','Mia wants to go outside.','She puts on it.','She puts it on.']]),
]
# Align the actual selected facets, not every incidental grammar feature in a passage.
by_id={x['id']:x for x in CASES}
by_id['P01']['lex']=[233,3871,6791,989,4607,10425]
# remove unused lexical anchor 233; friend etc actually in target text
by_id['P01']['lex'].remove(233)
by_id['P02']['lex']=[233,6698,1874,8304]
by_id['P03']['lex']=[233,2904,6578,6630]
by_id['P04']['lex']=[3659,3807]
by_id['P05']['lex']=[8983,5206,7528,10309]
by_id['P05']['core'].append('F03F04-PAST_BE_AGREE')
# 'opened' in a school/library inauguration context: the shop-opening lexical sense is not an exact match.
by_id['P05']['lex'].remove(7528)
by_id['P06']['lex']=[418,9902,233]
by_id['P06']['extension'].remove('F17F18-MANY_N')
by_id['P06']['extension'].remove('F11F12-HAVE_CONSUME')
by_id['P06']['extension'].append('F07F08-THERE_PL')
by_id['P06']['extension'].append('F25F26-ON_SURFACE')
by_id['P06']['title']='Quantity and requesting a drink'
by_id['P07']['lex']=[639,1389,233]
# Explicit degree threshold, not merely a question containing enough.
for v in by_id['P07']['variants']:
    v[4]=v[4].replace('All my books fit in the '+v[0]+' bag.', 'The '+v[0]+' bag is big enough for all my books.')
by_id['P08']['lex']=[233,3774,3871,6698,3807]
by_id['P08']['extension'].remove('F13F14-GIVE_REF')
# make recipient/pronoun forms explicit in both variants
for v in by_id['P08']['variants']:
    pron='her' if v[0]=='Mia' else 'him'
    v[4]=v[4].replace('give it back to '+v[0], 'give it back to '+pron)
    v[8]=v[8].replace('give it back to '+v[0], 'give it back to '+pron)
by_id['P09']['lex']=[8983,5206,476,8823,6791,6984,9958]
by_id['P09']['extension'].remove('F25F26-AT_TIME')
# Explicit destination and journey question, rather than relying on inferred destination.
for v in by_id['P09']['variants']:
    v[4]=v[4].replace('It takes ', 'It takes ').replace('to walk there.', 'to walk to the '+v[2]+'.')
    v[5]='How long does it take to walk to the '+v[2]+'?'
    v[7]=v[7].replace('to walk there.', 'to walk to the '+v[2]+'.')
by_id['P10']['lex']=[305,3311]
for v in by_id['P10']['variants']:
    # make the causal clause and speaker situation explicit; avoid ambiguous imperative narrator.
    who=v[0]; p='He' if who=='Ben' else 'She'
    v[4]=who+' wants to go outside. Mum says, "Put on your coat before you go out." '+who+' puts it on because it is cold outside. '+p+' takes it off after '+p.lower()+' comes home.'
# Research-only analysis anchors support diagnosis, not independent grammar targets.
ANALYSIS_SUPPORT={'F21F22-STILL_YET_CON','F27F28-NOUNORDER','F27F28-PRONORDER'}
# The following explicit per-case learner tasks narrow the generated items to actual target facets.
# (guided speaking cues, writing cues, transfer question)
TASKS={
 'P01':('Name the people, say where they are, and describe their state.','Write the two people as a subject, then use they to write their location and state.','Who does they refer to?'),
 'P02':('Say what the person often does, then what the person is doing now.','Write a habitual sentence and a sentence about the action now.','Is this action now or a regular habit?'),
 'P03':('Describe the background action and the event that interrupted it.','Join the past background and past event using when.','Does the background action have to be finished?'),
 'P04':('Say who has finished and who has not finished yet.','Write one already sentence and one not yet sentence.','Does not yet alone mean the person is still writing?'),
 'P05':('Say what happened to the building in the past and what the plan is.','Write the past passive sentence and the future plan.','Has the future visit already happened?'),
 'P06':('Ask for water and answer a how many question.','Write the request and the count answer using the given facts.','Can how much replace how many before these plural nouns?'),
 'P07':('Compare the two bags and explain which is suitable.','Write the comparison and explain why the smaller bag is unsuitable.','Which bag meets the stated size requirement?'),
 'P08':('Say who gave the book to whom, then state the condition for returning it.','Write the transfer and the conditional return using the given names.','Is the return guaranteed?'),
 'P09':('Give the directions and say the travel time.','Write the route instruction and the travel duration.','Does the duration tell us the clock time of arrival?'),
 'P10':('Say what the person wants to do and what happens to the coat.','Write the reason for putting the coat on and when it is taken off.','Where does it go in put it on?'),
}
CASES.append(dict(id='P11',title='Shopping and lexical valency',core=['F11F12-HAVE_CONSUME','F11F12-GO_ACTIVITY','F27F28-LOOKFOR'],extension=['F27F28-LOOKAT','F27F28-LOOKAFTER','F27F28-WAIT','F01F02-PS_HABIT'],lex=[639,8823],chunks=['SAFE_CHUNK_001585'],target='Have breakfast as consumption, go shopping as conventional activity, look for vs look at vs look after; not equivalent.',variants=[
 ['Mia','bag','shop','Mia has breakfast at home.','Mia has breakfast at home. She goes shopping with Ben. She is looking for a bag. Ben is looking at a red bag. They are waiting for Mum.','What is Mia looking for?','A bag.','She is looking for a bag.','Ben is looking at a red bag.','She is looking a bag.','She is looking for a bag.'],
 ['Ben','bag','shop','Ben has breakfast at home.','Ben has breakfast at home. He goes shopping with Lucy. He is looking for a bag. Lucy is looking at a blue bag. They are waiting for Dad.','What is Ben looking for?','A bag.','He is looking for a bag.','Lucy is looking at a blue bag.','He is looking a bag.','He is looking for a bag.']]))
# This case does not test habitual frequency nor looking after; retain as outside target.
CASES[-1]['extension'].remove('F27F28-LOOKAFTER'); CASES[-1]['extension'].remove('F01F02-PS_HABIT')
# Shopping is used with inflection 'goes shopping'; lexical sense reference is not an exact surface check.
TASKS['P11']=('Say the activity and distinguish searching from looking at an object.','Write what each person is looking for or looking at.','Does looking for a bag mean the person has already found it?')
# Explicit R question and expected answer (scenario-specific where needed).
R_ANS={
'P01':['Tom and Ben.','Mia and Lucy.'],'P02':['Now.','Now.'],'P03':['No.','No.'],'P04':['No.','No.'],'P05':['No.','No.'],'P06':['No.','No.'],'P07':['The red bag.','The green bag.'],'P08':['No.','No.'],'P09':['No.','No.'],'P10':['Between the verb and the particle.','Between the verb and the particle.'],'P11':['No.','No.']}
# Actual reference outputs for speaking/writing, distinct from the closed-answer listening test.
for a in CASES:
 for i,v in enumerate(a['variants']):
    p=a['id']; who=v[0]; male=who in ('Ben','Tom','Tom and Ben'); pron='He' if male else 'She'
    ref=v[7]+' '+v[8]
    if p=='P01':ref=v[3]+' '+ref
    elif p=='P02':ref=v[8]+' '+v[7]
    elif p=='P03':ref=v[3][:-1]+' when '+v[2]+'.'
    elif p=='P05':ref=v[3]+' '+v[7]
    elif p=='P06':ref=v[8]+' '+v[7]
    elif p=='P07':ref=v[7]+' The '+v[0]+' bag is big enough for all my books. '+v[8]
    elif p=='P09':ref=v[8]+' '+v[7]
    elif p=='P10':ref=who+' puts it on because it is cold outside. '+v[7]
    elif p=='P11':ref=v[4].split('. ')[1]+'. '+v[7]+' '+v[8]
    v.append(ref)
# Narrow the prompts to the actual reference response, with explicit scenario facts available.
TASKS['P01']=('Name the people, then say where they are and how they feel.','Write three sentences. Introduce both people, use they for their location, then describe their state.','Who does they refer to?')
TASKS['P10']=('Say why the person puts the coat on and when it is taken off.','Write a reason with because and a time clause with after, referring to the coat as it.','Where does it go in put it on?')
TASKS['P11']=('Say the shopping activity and distinguish searching from looking at an object.','Write the shopping activity and what each person is looking for or looking at.','Does looking for a bag mean the person has already found it?')
# Final alignment edits from reading the authored test materials.
by_id['P05']['lex'].append(10044)
by_id['P06']['lex'].append(8448)
for v in by_id['P06']['variants']:
    v[4]=v[4].replace('Can I have some water?', 'I ask Mum, "Can I have some water?"')
TASKS['P01']=(TASKS['P01'][0],TASKS['P01'][1],'Who does "they" refer to?')
TASKS['P02']=(TASKS['P02'][0],TASKS['P02'][1],'Is the action after "Look!" happening now or a regular habit?')
CASES[-1]['lex']=[639,421,8741]
by_id['P04']['extension'].append('F01F02-PC_IN_PROGRESS')
# Writing & speaking use scenario fact cards, not the full text as an answer to copy.
FACT_CUES={
'P01':['friends / both in the park / happy','friends / both in the classroom / tired'],
'P02':['often read books in the morning / read a comic now','often read books in the morning / read a story now'],
'P03':['read a book (background) / Mum came in','draw a picture (background) / Dad came in'],
'P04':['Ben: homework complete / Mia: homework incomplete','Lucy: homework complete / Tom: homework incomplete'],
'P05':['school opened: 2010 / visit Monday (plan)','library opened: 2015 / visit Friday (plan)'],
'P06':['ask Mum for water / two apples on the table','ask Mum for water / three books on the table'],
'P07':['red bag larger / holds all books / blue bag too small','green bag larger / holds all books / black bag too small'],
'P08':['Mia gave Ben a book / finish today (condition) / return tomorrow','Tom gave Lucy a book / finish today (condition) / return tomorrow'],
'P09':['along road / past bank / turn left at school / walk to library: five minutes','along road / past park / turn left at library / walk to shop: ten minutes'],
'P10':['cold outside / put coat on / take off after coming home','cold outside / put coat on / take off after coming home'],
'P11':['Mia: go shopping with Ben / search for bag / Ben looks at red bag','Ben: go shopping with Lucy / search for bag / Lucy looks at blue bag']}
# Use distinct, visible task prompts, with scope-bounded diagnosis.
for a in CASES:
 if a['id']=='P09':
  for v in a['variants']:
   v[11]=v[8]+' You turn left at the '+v[0]+'. '+v[7]
# Same spelling does NOT authorize the FLY sense in a clothing scenario.
by_id['P10']['chunks']=['SAFE_CHUNK_002662','SAFE_CHUNK_003111']
# The explicit case-specific sense contract is checked against original chunk and safe layer.
CHUNK_SENSES={
 'SAFE_CHUNK_000149':('next to',None),
 'SAFE_CHUNK_001585':('go shopping',None),
 'SAFE_CHUNK_002002':('in the morning',None),
 'SAFE_CHUNK_002105':('how many',None),
 'SAFE_CHUNK_002662':('put on sth or put sth on','CLOTHES'),
 'SAFE_CHUNK_003111':('take off sth or take sth off','REMOVE')}

# Distinguish reading comprehension from grammar metalanguage; use passage-specific
# questions and contrasts rather than reusing the listening question.
READING_PROBES={
 'P01': [('Who does "they" refer to?','Tom and Ben.','Ben only.'),('Who does "they" refer to?','Mia and Lucy.','Mia only.')],
 'P02': [('Is the action after "Look!" happening now or a regular habit?','Now.','A regular habit.'),('Is the action after "Look!" happening now or a regular habit?','Now.','A regular habit.')],
 'P03': [('Who came in while Ben was reading?','Mum.','Dad.'),('Who came in while Mia was drawing?','Dad.','Mum.')],
 'P04': [('Who is still writing?','Mia.','Ben.'),('Who is still writing?','Tom.','Lucy.')],
 'P05': [('Which building was opened in 2010?','The school.','The library.'),('Which building was opened in 2015?','The library.','The school.')],
 'P06': [('What does the speaker ask Mum for?','Some water.','Some apples.'),('What does the speaker ask Mum for?','Some water.','Some books.')],
 'P07': [('Which bag is too small?','The blue bag.','The red bag.'),('Which bag is too small?','The black bag.','The green bag.')],
 'P08': [('Will Ben give the book back tomorrow even if he does not finish it today, according to the passage?','The passage does not say.','Yes, definitely.'),('Will Lucy give the book back tomorrow even if she does not finish it today, according to the passage?','The passage does not say.','Yes, definitely.')],
 'P09': [('Which place do you go past?','The bank.','The school.'),('Which place do you go past?','The park.','The library.')],
 'P10': [('Why does Ben put his coat on?','Because it is cold outside.','Because it is hot outside.'),('Why does Mia put her coat on?','Because it is cold outside.','Because it is hot outside.')],
 'P11': [('Who is looking at a red bag?','Ben.','Mia.'),('Who is looking at a blue bag?','Lucy.','Ben.')],
}
CASES[-1]['target']='Have breakfast as consumption, go shopping as a conventional activity, look for versus look at, and wait for; these are distinct patterns.'
