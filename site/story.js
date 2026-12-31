// Independent Japanese guide notes; map illustrations extracted from the supplied v1.8.19 ROM.
const storySourceAnchors=['oak-s-welcome-settings','new-bark-town','cherrygrove-city','route-32','route-34','ecruteak-city','olivine-city','olivine-city-lighthouse-revisited','route-42-suicune-sighting-2','goldenrod-radio-tower-rocket-takeover','route-44','new-bark-town-master-ball','new-bark-town-elm-s-s-ticket','route-16','vermilion-city-revisited-snorlax','mt-silver-red'];
const storyChapters=[
{title:'冒険の準備',goal:'ゲーム設定を確定する',verified:true,steps:[
['タイトルから新規ゲーム','「さいしょから はじめる」を選択。オーキド博士の説明を進め、主人公の外見と名前を決める。','01-title.png','02-new-game.png','03-oak.png'],
['ゲームモードを決める','通常攻略ならおすすめ設定から開始する。技の世代、物理・特殊の変更などにより育成や戦い方が変わるので確認する。','04-mode.png','05-features.png'],
['追加ルールを確認する','再現性を保ちたい場合はランダム化とナズロックをオフにする。難易度や経験値倍率、回復制限も選択できる。','06-random.png','07-nuzlocke.png','08-difficulty.png','09-challenges.png'],
['設定を確定','Rで設定ページを進め、最後のセーブ確認で「はい」を選ぶ。','10-confirm.png']
]},
{title:'ワカバタウン〜29ばんどうろ',goal:'最初のポケモンを受け取り、町の西へ',verified:true,steps:[
['自室から1階へ','右上の時計を調べ、時刻を決定する。時計の左側の階段から1階へ降りる。','11-bedroom.png','12-clock.png','13-downstairs.png'],
['母親の話を聞く','1階で母親に呼び止められる。話を進めてランニングシューズを受け取る。玄関マットから外へ。','14-mother.png','15-running-shoes.png'],
['ウツギ研究所へ向かう','自宅から西側の研究所へ入る。奥のウツギ博士に話しかけ、おつかいの説明を聞く。','16-newbark.png','17-lab-exterior.png','18-lab-entry.png','19-elm.png'],
['最初のポケモンを選ぶ','研究所の台を南側から調べる。左がチコリータ、中央がヒノアラシ、右がワニノコ。選択画面で「はい」を選ぶ。','21-chikorita.png','20-cyndaquil.png','22-totodile.png'],
['博士への報告を忘れずに','ポケモンを選んだあと、もう一度ウツギ博士に話す。ポケモンじいさんへの用件を確認し、研究所の出口で助手からキズぐすりを受け取る。','24-partner.png','25-errand.png','26-potion.png'],
['西の29ばんどうろへ','ワカバタウンを西に進む。草むらに入ると野生戦が始まる。実際にオタチLv3と遭遇した。必要に応じて戦うか逃げる。','27-route29.png','28-wild-encounter.png','29-battle-menu.png']
]},
{title:'ヨシノシティ〜最初のジム',goal:'ウイングバッジ',steps:[
['29ばんどうろを西へ','ヨシノシティを目指す。ポケモンセンターを見つけたら回復し、街の案内を受ける。'],
['ポケモンじいさんの家と図鑑','ヨシノの北から30ばんどうろへ。西側は対戦中のトレーナーに塞がれているので、分岐を東へ進む。ポケモンじいさんからふしぎなタマゴ、オーキド博士から図鑑を受け取る。ウツギ博士の電話が来たらヨシノで回復してワカバへ戻る。'],
['キキョウシティへ','帰路でライバルと対戦する。研究所でライバルの名前を決め、タマゴを渡すと助手からモンスターボール5個を受け取れる。30ばんどうろの西側の道が開通するので、31ばんどうろ経由でキキョウへ。マダツボミのとうを攻略し、ひでんマシン05（フラッシュ）を入手してジムへ進む。'],
['ハヤトに勝利','ひこうタイプ対策を準備してジムへ。旧版資料ではハヤトはポッポLv8・ヨルノズクLv11。勝利するとフラッシュをフィールドで使える。電話の後、キキョウのセンターにいる助手からタマゴを受け取る。孵化後はトゲピー系統を連れて博士へ報告すると、かわらずのいしを入手できる。']
]},
{title:'ヒワダタウンとヤドンのいど',goal:'インセクトバッジ',steps:[
['32ばんどうろから南へ','つながりのどうくつを抜け、33ばんどうろ経由でヒワダタウンに入る。'],
['ヤドンのいど','ガンテツに話してヤドンのいどへ。ロケット団員と幹部のランスを倒すとヒワダジムが開放される。以後、ガンテツのボール作りを利用できる。'],
['ツクシのジム','むしタイプの手持ちに備えて回復して挑む。勝利後、西側の出口からウバメのもりを目指す。'],
['ライバル戦と森','ライバルを倒して森へ。逃げるカモネギに合計6回接触する。最後は背後から話しかけて持ち主へ戻す。ひでんマシン01（いあいぎり）を入手したら近くの小さな木を切り、森を抜ける。']
]},
{title:'コガネシティ',goal:'レギュラーバッジ',steps:[
['34ばんどうろ','育て屋のある道を北へ進む。育成施設は寄り道に使える。'],
['コガネの街を調べる','ラジオとうの受付でクイズに回答（旧版の順序：はい・はい・いいえ・はい・いいえ）してラジオを入手。受付近くにいるアカネがジムへ帰ると対戦可能になる。'],
['アカネ戦','旧版資料ではピッピLv20、ヒメグマLv20、ミルタンクLv21。勝利直後はアカネが泣いてバッジをくれないので、出口に向かってから再度話しかける。ジム横の花屋でゼニガメじょうろを受け取る。'],
['36ばんどうろの障害を解決・いわくだき','35ばんどうろ・しぜんこうえんを通って36ばんどうろ西側へ。ゼニガメじょうろをウソッキーに使い、捕獲または撃破。東側のNPCからひでんマシン06（いわくだき）を受け取り、37ばんどうろを北へ。']
]},
{title:'エンジュシティ',goal:'ファントムバッジ',steps:[
['踊り場と塔','まいこはんに関係する施設、やけたとうを訪れる。ライバル戦と伝説のポケモンに関するイベントを進める。'],
['なみのりの入手条件','踊り場のイベントを確認する。ひでんマシン03（なみのり）の入手と使用条件を確認する。'],
['マツバ戦','ゴーストタイプへの対策を用意し、ジムを攻略する。勝利後は38・39ばんどうろへ。39ばんどうろに入る際のバオバとの会話では、金色を選ぶとホウオウ、銀色を選ぶとルギアがリーグ前の伝説イベントになる。もう片方は後で出会える。']
]},
{title:'アサギ〜タンバ',goal:'ショックバッジ',steps:[
['アサギのとうだい','アサギのカフェでひでんマシン04（かいりき）を入手。灯台の上層まで進み、ミカンと病気のポケモンについて話す。'],
['海を渡る','なみのりで40・41ばんすいどうを進み、タンバシティへ向かう。'],
['薬を受け取る','タンバの薬屋でひでんのくすりを受け取る。ツボツボを預けてくれる民家の南側が目印。シジマのジムにも挑戦する。'],
['シジマ戦','かくとうタイプへの対策を準備する。勝利後、ひでんマシン02（そらをとぶ）を入手する。']
]},
{title:'アサギへの帰還',goal:'スチールバッジ',steps:[
['灯台へ薬を届ける','アサギへ戻り、灯台のミカンに薬を渡す。ジムへ戻るイベントを進める。'],
['ミカン戦','はがねタイプに有効なほのお・じめん・かくとう技を準備してジムに挑む。'],
['寄り道','47ばんどうろ方面とサファリゾーンも確認できる。解放条件はプレイ中のバージョンで確認する。']
]},
{title:'チョウジといかりのみずうみ',goal:'アイスバッジ',steps:[
['42ばんどうろ','エンジュの東を通ってチョウジへ。途中のスリバチやまは必要に応じて探索する。'],
['いかりのみずうみ','43ばんどうろから北へ。赤いギャラドス（旧版ではLv30）を捕獲または撃破してあかいウロコを受け取る。岸に戻りカイリューのそばにいるワタルに話しかける。'],
['ロケット団のアジト','チョウジの土産物屋から地下へ。監視像の連戦は隠しスイッチで止められる。下の階で団員2人から合言葉を聞き、幹部戦後にヤミカラスを追いかける。ワタルとの共闘後、装置につながれたマルマイン3匹を捕獲または撃破。ひでんマシン08（うずしお）を受け取る。'],
['ヤナギ戦','アジトを解決後、ジムへ。こおりタイプへの対策を用意して勝利する。']
]},
{title:'コガネのラジオとう',goal:'ロケット団の事件を解決する',steps:[
['ラジオとうへ急ぐ','コガネのラジオとうに入り、団員を倒しながら上階へ。偽物の局長を倒すと、地下の扉を開けるためのちかのかぎが手に入る。'],
['地下通路とライバル','地下通路の扉をちかのかぎで開ける。ライバルを倒し、壁のスイッチでシャッターを開けて奥の倉庫へ。局長を救出してカードキーを受け取る。デパートの地下経由で地上へ。'],
['放送局を奪還','3階のシャッターをカードキーで開けて上階へ。幹部を全員倒すと事件解決。バオバの選択に応じたにじいろのはね／ぎんいろのはねを受け取る。チョウジ東の44ばんどうろへ進む。']
]},
{title:'フスベシティ',goal:'ライジングバッジ',steps:[
['こおりのぬけみち','44ばんどうろから洞窟へ入り、氷床や仕掛けを攻略する。ひでんマシン07（たきのぼり）の入手も確認する。'],
['イブキ戦','フスベのジムでドラゴンタイプに備える。こおりなどの有効打と回復手段を準備する。'],
['りゅうのあな','ジム勝利後、北のりゅうのあなへ。なみのり・うずしおで奥のほこらに入り、長老の質問に回答する。旧版の正解の意味は「友達・修行・誰でも・愛情・両方」。イブキからバッジを受け取り、戻って長老に話すと特別なミニリュウを受け取れる条件がある。']
]},
{title:'伝説のポケモンとジョウトリーグ',goal:'四天王・ワタルを倒して殿堂入り',steps:[
['研究所とまいこはん','8バッジ取得後、研究所のウツギ博士に会いマスターボールを受け取る。エンジュのおどりばでまいこはん5人との連戦（旧版ではブイズ各Lv48）に勝利すると、選んだ伝説に対応した鈴が手に入る。'],
['伝説イベント','金色を選んでいればスズのとう、銀色を選んでいればうずまきじまへ。はねと鈴を持っていることを確認し、最奥で伝説ポケモンに会う。捕獲を狙うなら直前にセーブする。'],
['リーグへの道','27・26ばんどうろ、トージョウのたき、チャンピオンロードを抜ける。ライバル戦や道中の回復を想定して準備する。'],
['四天王とチャンピオン','セキエイこうげんで回復し、イツキ、キョウ、シバ、カリン、ワタルとの連戦を突破する。殿堂入りでジョウト編クリア。']
]},
{title:'カントーに渡る',goal:'新しい8つのジムを巡る',steps:[
['船に乗る','殿堂入り後、ウツギ博士からふねのチケットを受け取る。アサギの港からクチバへ向かう。'],
['クチバのマチス','でんきタイプに有効なじめん技を準備してジムへ。'],
['ヤマブキのナツメ','北へ進み、エスパータイプ対策を用意する。ジムのワープなどを突破する。'],
['タマムシのエリカ','西へ進んでくさタイプのジムを攻略。必要に応じて街の買い物や施設を利用する。']
]},
{title:'セキチクと発電所',goal:'アンズ・カスミ戦',steps:[
['セキチクへ','タマムシから南の道路を経由し、セキチクのジムを目指す。どくタイプ対策を準備してアンズに挑む。'],
['ハナダ方面へ','東側の道路やシオン方面からハナダへ向かう。イワヤマトンネルや発電所のイベントを確認する。'],
['発電所の部品を探す','ハナダで発電所の事件に関係する人物を追う。発電所で管理者と警備員に話し、ハナダジムで団員と遭遇。24ばんどうろの橋でその団員に勝つ。ジム中央の水場の南側で光る床を調べ、きかいのぶひんを回収して管理者へ届ける。旧版では復旧後サンダーLv50の場所が開放される。'],
['カスミ戦','ハナダ北側のイベントでカスミをジムに戻し、みずタイプ対策を準備して挑む。']
]},
{title:'ニビ・グレン・トキワ',goal:'カントー8バッジを揃える',steps:[
['カビゴンを起こす','発電所復旧後、シオンのラジオとうでラジオの機能を更新。クチバに戻りカビゴンを調べると旧版ではLv50で戦闘になる。捕獲または撃破してディグダのあなを抜け、2ばんどうろからニビへ。'],
['タケシ戦','いわタイプに強いみず・くさ・かくとう技が有効。ニビのジムを攻略する。'],
['グレン方面','トキワ、マサラの順に南へ進み、なみのりでグレンやふたごじま方面へ。カツラのジムを攻略する。'],
['グリーン戦','15個目のバッジ取得後にグレンじま中央のグリーンへ話しかける。トキワジムへ戻るので最後のジム戦に挑む。旧版ではLv67〜69の6匹を使用する。']
]},
{title:'シロガネやま・レッド',goal:'レッド撃破',steps:[
['オーキド博士に報告','全16バッジを揃えてマサラタウンのオーキド研究所へ。博士に話すとシロガネやまへの道が開く。チャンピオンロードへ通じるゲートを経由して西へ。'],
['最終準備','高レベルの手持ち、回復アイテム、必要なひでん技を準備する。途中の追加イベント・伝説ポケモンは任意で探索する。'],
['シロガネやまへ','解放された道からシロガネやまを進み、レッドのいる場所を探す。戦闘の前にセーブする。'],
['レッドと対決','多タイプへの有効打を揃える。レッド撃破後はスタッフロールが流れ、ワカバの自宅に戻る。ここがメインストーリーの終点。残りの図鑑・伝説・バトルフロンティアは任意。']
]}];
function openRomMap(entry){
 let dialog=document.getElementById('rom-map-dialog');
 if(!dialog){dialog=node('dialog');dialog.id='rom-map-dialog';dialog.className='rom-map-dialog';document.body.append(dialog);}
 const bar=node('div',undefined,'dialog-head');const title=node('h2',entry.label);const close=node('button','閉じる');close.onclick=()=>dialog.close();bar.append(title,close);
 const img=node('img');img.src=entry.image;img.alt=entry.label;img.width=entry.width;img.height=entry.height;
 const scroll=node('div',undefined,'rom-map-scroll');scroll.append(img);
 dialog.replaceChildren(bar,scroll);dialog.showModal();
}
function storyPage(){
 const container=node('section',undefined,'story');const hero=node('div',undefined,'story-intro');
 const pic=node('img');pic.src='screens/v1.8.19/01-title.png';pic.alt='添付ROMのタイトル画面';pic.width=240;pic.height=160;
 const textBox=node('div');textBox.append(node('p','日本語パッチ v1.8.19','story-kicker'),node('h2','冒険の攻略チャート'),node('p','最初の設定から殿堂入り・レッド戦まで。各章に日本語ROMから直接読み出した地図画像を掲載。'));
 hero.append(pic,textBox);container.append(hero);
 container.append(node('p','攻略の流れは開発元の旧版攻略資料を参考にした日本語の要約です。地図画像は提供された v1.8.19 ROM の地形データを直接描画しています。NPC・会話・演出・時刻による変化は含まれず、後半のイベント発生条件はROM上で未検証です。レベル・クイズなどは旧版の英語攻略に記載された参考情報です。','notice'));
 const progress=node('p','','count');container.append(progress);
 const toc=node('div',undefined,'story-toc');container.append(toc);
 const checks=JSON.parse(localStorage.getItem('hns-story-progress')||'{}');
 function update(){const done=storyChapters.reduce((a,c,i)=>a+c.steps.filter((_,j)=>checks[i+'-'+j]).length,0);progress.textContent='進行チェック：'+done+' / '+storyChapters.reduce((a,c)=>a+c.steps.length,0)+' 手順';localStorage.setItem('hns-story-progress',JSON.stringify(checks))}
 for(let i=0;i<storyChapters.length;i++){
  const c=storyChapters[i];const jump=node('button',String(i+1).padStart(2,'0')+' '+c.title,'story-jump');
  const id='story-chapter-'+i;jump.onclick=()=>{const target=document.getElementById(id);target.open=true;target.scrollIntoView({behavior:'smooth',block:'start'})};toc.append(jump);
  const chapter=node('details',undefined,'story-chapter');chapter.id=id;chapter.open=i<2;
  const summary=node('summary');const hd=node('div');hd.append(node('span','CHAPTER '+String(i+1).padStart(2,'0'),'story-kicker'),node('h2',c.title),node('p',c.goal,'count'));summary.append(hd,node('span',c.verified?'実プレイ＋地図':'ROM抽出地図あり',c.verified?'status verified':'status pending'));chapter.append(summary);
  const list=node('ol',undefined,'story-steps');
  c.steps.forEach((s,j)=>{
   const li=node('li',undefined,'story-step');const bar=node('label',undefined,'step-label');const cb=node('input');cb.type='checkbox';cb.checked=!!checks[i+'-'+j];cb.onchange=()=>{checks[i+'-'+j]=cb.checked;update()};bar.append(cb,node('strong',s[0]));li.append(bar,node('p',s[1]));
   if(s.length>2){let gallery=node('div',undefined,'story-gallery');for(const filename of s.slice(2)){const a=link('', 'screens/v1.8.19/'+filename);a.target='_blank';a.rel='noopener';const img=node('img');img.src='screens/v1.8.19/'+filename;img.alt=s[0]+'の実際のゲーム画面';img.width=240;img.height=160;img.loading='lazy';a.append(img);gallery.append(a)}li.append(gallery)}
   list.append(li)
  });chapter.append(list);
  const refs=node('div',undefined,'story-source-link');const ref=link('開発元の英語攻略（該当箇所）','https://pokemonhns-development.github.io/pokehns-expansion-documentation/walkthrough.html#'+storySourceAnchors[i]);ref.target='_blank';ref.rel='noopener';refs.append(ref);chapter.append(refs);
  const maps=node('section',undefined,'rom-maps');
  maps.append(node('h3','この章の地図'),node('p','ROMから直接描画した地形。画像をタップして拡大できます。','count'));
  const grid=node('div',undefined,'rom-map-grid');maps.append(grid);chapter.append(maps);container.append(chapter);
  let requested=false;
  async function loadMaps(){
    if(!chapter.open||requested)return;requested=true;grid.textContent='地図を読み込み中…';
    try{
      const res=await fetch('map-previews/'+String(i+1).padStart(2,'0')+'.json');
      if(!res.ok)throw Error('地図の取得に失敗しました');
      const data=await res.json();grid.replaceChildren();
      for(const entry of data){
        const button=node('button',undefined,'rom-map-card');button.type='button';
        const img=node('img');img.src=entry.image;img.alt=entry.label+'（ROM抽出地図）';img.loading='lazy';img.width=entry.width;img.height=entry.height;
        button.append(img,node('span',entry.label));button.onclick=()=>openRomMap(entry);grid.append(button);
      }
    }catch(error){requested=false;grid.textContent='地図を取得できませんでした。章を開き直して再試行してください。'}
  }
  chapter.addEventListener('toggle',loadMaps);loadMaps();
 }
 update();container.append(node('p','冒頭のスクリーンショットは実プレイ画面、地図はROMからの静的描画です。ROMファイルや素材データは公開していません。','source'),source('walkthrough'));
 main.append(container)
}
