# Explicit risk-based QA expectations; this file does not import the product engine.
from pathlib import Path
import json
P=Path(__file__).resolve().parent
m=json.loads((P/'manifest.json').read_text()); tasks={x['id']:x for x in m['tasks']}
F={"ok":"本題目標達成。","supported":"在支援下完成；接著用不同題目取得新證據。","fresh":"本題目標達成。這是新題作答紀錄，不代表已掌握。","fresh_fail":"本次未能確認目標達成，保留原回答供複核。","article":"留意冠詞後第一個發音，以及物件是否已介紹過。","definite":"這些物件已介紹過，請檢查已知物件前的限定詞。","expand":"你說出了部分資訊。這題需要完整句子：誰、做什麼、看到什麼？","short_location":"位置資訊已表達。這題需要完整句子：請加上物件和 BE 動詞。","be":"請檢查主詞與 BE 動詞是否相符。","location":"請再確認物件在裡面，還是在上面。","clarify":"我還不能確定你的意思。請換一種說法，或說 I don’t know。","unknown":"仍需複核你的原回答；保留未評定紀錄，另取新題證據（若有適用新題）。","failed":"目前仍需補強，保留原回答與後續新題證據。","communicate":"意思清楚，我們繼續。"}
GOOD={"B01":"a book","B02":"an old book","B03":"I can see a red pen.","B04":"The book is in the bag.","T01":"an apple","T02":"The apple is in the box.","R01":"a bag","R02V":"an old bag","R02":"a small bag","R03":"I can see an old bag.","R03A":"I can see a small bag.","R04":"The pen is in the bag."}
MAIN=['B01','B02','B03','B04','T01','T02']
def row(id,answer,category,meaning,form,communication,stage,action,behavior,feedback,met=False):
 t=tasks[id];return dict(task_id=id,answer=answer,category=category,meaning=meaning,target_form=form,communication=communication,assistance_level=stage,action=action,behavior=behavior,feedback=feedback,task_met=met,independent=stage=='NONE',independent_target_evidence=stage=='NONE' and met and t['goal']=='FORM')
def good(id,stage='NONE',action=None,answer=None):
 action=action or ('COMPLETE' if id=='T02' else 'NEXT'); f=F['fresh'] if tasks[id]['phase'] in ['reassessment','transfer'] else F['ok'] if stage=='NONE' else F['supported'];return row(id,answer or GOOD[id],'TARGET_MET','PASS','PASS','PASS',stage,action,'CONTINUE',f,True)
def bad(id,answer,category='ARTICLE_SELECTION',meaning='PASS',form='FAIL',comm='PASS',stage='NONE',action='HINT',behavior='CUE',feedback=None):
 return row(id,answer,category,meaning,form,comm,stage,action,behavior,feedback or F['article'])
def model(id,answer,stage='PROMPT',category='ARTICLE_SELECTION',meaning='PASS',form='FAIL',comm='PASS'):
 return bad(id,answer,category,meaning,form,comm,stage,'MODEL','MODEL','示範：\n'+tasks[id]['model']+'\n請試著自己再說一次。')
def unknown(id,answer,stage='NONE',action='CLARIFY',behavior='CLARIFY',feedback=None):
 return bad(id,answer,'MANUAL_REVIEW','UNKNOWN','UNKNOWN','UNKNOWN',stage,action,behavior,feedback or F['clarify'])
def complete(overrides):return [x for id in MAIN for x in overrides.get(id,[good(id)])]
sc=[]
def add(id,steps,reviews=[],mode='FORM',recheck=None):
 sc.append(dict(id=id,mode=mode,steps=steps,expected_review=reviews,expected_recheck=recheck or {}))
add('R1S01_direct',complete({'B03':[good('B03',answer='I see a red pen.')],'B04':[good('B04',answer='It is in the bag.')]}))
add('R1S02_vowel_and_expand',complete({'B02':[bad('B02','a old book'),good('B02','PROMPT','REASSESS_NEW_ITEM'),good('R02V',action='REASSESS_NEW_ITEM'),good('R02')],'B03':[bad('B03','a red pen','CLAUSE_INCOMPLETE','PARTIAL','FAIL','PARTIAL',behavior='EXPAND',feedback=F['expand']),good('B03','PROMPT','REASSESS_NEW_ITEM'),good('R03')]}))
add('R1S03_direct_model_article',complete({'B01':[model('B01',"I don't know",'NONE','MANUAL_REVIEW','UNKNOWN','UNKNOWN','UNKNOWN'),good('B01','MODEL','REASSESS_NEW_ITEM'),good('R01')],'B03':[bad('B03','I can see an red pen.'),good('B03','PROMPT','REASSESS_NEW_ITEM'),good('R03A')]}))
add('R1S04_unknown_after_support',complete({'B01':[bad('B01','an book'),unknown('B01','a volume','PROMPT','REASSESS_NEW_ITEM','REVIEW',F['unknown']),good('R01')],'B02':[bad('B02','a old book'),model('B02','a old book'),unknown('B02','something','MODEL','REASSESS_NEW_ITEM','REVIEW',F['unknown']),good('R02V',action='REASSESS_NEW_ITEM'),good('R02')]}),['B01','B02'],recheck={'B01':['R01'],'B02':['R02V','R02']})
add('R1S05_clarify_and_fail',complete({'B01':[unknown('B01','a novel'),unknown('B01','a volume','CLARIFICATION','REASSESS_NEW_ITEM','REVIEW',F['unknown']),bad('R01','an bag',action='NEXT',behavior='REVIEW',feedback=F['fresh_fail'])],'B04':[bad('B04','The book are in the bag.','BE_AGREEMENT',feedback=F['be']),model('B04','The book are in the bag.',category='BE_AGREEMENT'),bad('B04','The book are in the bag.','BE_AGREEMENT',stage='MODEL',action='REASSESS_NEW_ITEM',behavior='REVIEW',feedback=F['failed']),good('R04')]}),['B01','R01','B04'],recheck={'B01':['R01'],'B04':['R04']})
add('R1S06_changed_error_transfer',complete({'B04':[bad('B04','The book is on the bag.','LOCATION_MEANING','FAIL','PASS','FAIL',feedback=F['location']),bad('B04','in the bag','CLAUSE_INCOMPLETE',stage='PROMPT',feedback=F['short_location']),good('B04','PROMPT','REASSESS_NEW_ITEM'),good('R04')],'T01':[bad('T01','a apple',action='NEXT',behavior='REVIEW',feedback=F['fresh_fail'])],'T02':[unknown('T02','something','NONE','COMPLETE','REVIEW',F['fresh_fail'])]}),['T01','T02'])
add('R1S07_dialog_short',[row('C01','A red pen.','COMMUNICATION_MET','PASS','NOT_REQUIRED','PASS','NONE','NEXT','CONTINUE',F['communicate'],True),row('C02','In the bag.','COMMUNICATION_MET','PASS','NOT_REQUIRED','PASS','NONE','COMPLETE','CONTINUE',F['communicate'],True)],mode='MEANING')
add('R1S08_dialog_recast',[row('C01','I see an red pen.','ARTICLE_SELECTION','PASS','FAIL','PASS','NONE','NEXT','RECAST','意思清楚。可以參考：'+tasks['C01']['model'],True),row('C02','It is in the bag.','TARGET_MET','PASS','PASS','PASS','NONE','COMPLETE','CONTINUE',F['communicate'],True)],mode='MEANING')
add('R1S09_clarified_original',complete({'B01':[unknown('B01','a novel'),good('B01','CLARIFICATION','REASSESS_NEW_ITEM'),good('R01')],'B04':[bad('B04','The book is in bag',feedback=F['definite']),good('B04','PROMPT','REASSESS_NEW_ITEM'),good('R04')]}),['B01'],recheck={'B01':['R01']})
(P/'plan.json').write_text(json.dumps({'schema':'R04R1-UAT-1','scenarios':sc},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(sc),sum(len(s['steps']) for s in sc))
