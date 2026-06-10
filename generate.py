#!/usr/bin/env python3
"""Generate cat-globe/index.html from The Cat API breeds JSON (/tmp/catbreeds.json)."""
import json

breeds = json.load(open('/tmp/catbreeds.json'))

# country_code -> (lat, lng, origin_ja)
COORD = {
    'EG': (26.8, 30.8, 'エジプト'),
    'GR': (39.0, 22.0, 'ギリシャ'),
    'US': (39.5, -98.4, 'アメリカ'),
    'AE': (24.0, 54.0, 'アラブ首長国連邦'),
    'AU': (-25.0, 134.0, 'オーストラリア'),
    'FR': (46.6, 2.4, 'フランス'),
    'GB': (54.0, -2.0, 'イギリス'),
    'MM': (21.0, 96.0, 'ミャンマー（ビルマ）'),
    'CA': (56.0, -106.0, 'カナダ'),
    'CY': (35.0, 33.0, 'キプロス'),
    'RU': (60.0, 90.0, 'ロシア'),
    'CN': (35.0, 105.0, '中国'),
    'JP': (36.0, 138.0, '日本'),
    'TH': (15.0, 100.0, 'タイ'),
    'IM': (54.2, -4.5, 'マン島'),
    'IR': (32.0, 53.0, 'イラン（ペルシャ）'),
    'NO': (62.0, 10.0, 'ノルウェー'),
    'SO': (6.0, 46.0, 'ソマリア'),
    'SP': (1.35, 103.8, 'シンガポール'),
    'TR': (39.0, 35.0, 'トルコ'),
}

NAME_JA = {
    'abys': 'アビシニアン', 'aege': 'エーゲ', 'abob': 'アメリカン・ボブテイル',
    'acur': 'アメリカン・カール', 'asho': 'アメリカン・ショートヘア', 'awir': 'アメリカン・ワイヤーヘア',
    'amau': 'アラビアン・マウ', 'amis': 'オーストラリアン・ミスト', 'bali': 'バリニーズ',
    'bamb': 'バンビーノ', 'beng': 'ベンガル', 'birm': 'バーマン（神聖バーマン）',
    'bomb': 'ボンベイ', 'bslo': 'ブリティッシュ・ロングヘア', 'bsho': 'ブリティッシュ・ショートヘア',
    'bure': 'バーミーズ', 'buri': 'バーミラ', 'cspa': 'カリフォルニア・スパングルド',
    'ctif': 'シャンティリー・ティファニー', 'char': 'シャルトリュー', 'chau': 'シャウジー',
    'chee': 'チートー', 'csho': 'カラーポイント・ショートヘア', 'crex': 'コーニッシュ・レックス',
    'cymr': 'サイミック', 'cypr': 'キプロス', 'drex': 'デボン・レックス',
    'dons': 'ドンスコイ', 'lihu': 'ドラゴン・リー（中国狸花猫）', 'emau': 'エジプシャン・マウ',
    'ebur': 'ヨーロピアン・バーミーズ', 'esho': 'エキゾチック・ショートヘア', 'hbro': 'ハバナ・ブラウン',
    'hima': 'ヒマラヤン', 'jbob': 'ジャパニーズ・ボブテイル', 'java': 'ジャバニーズ',
    'khao': 'カオマニー', 'kora': 'コラット', 'kuri': 'クリリアン・ボブテイル',
    'lape': 'ラパーマ', 'mcoo': 'メインクーン', 'mala': 'マラヤン', 'manx': 'マンクス',
    'munc': 'マンチカン', 'nebe': 'ネベロング', 'norw': 'ノルウェージャン・フォレスト・キャット',
    'ocic': 'オシキャット', 'orie': 'オリエンタル', 'pers': 'ペルシャ', 'pixi': 'ピクシーボブ',
    'raga': 'ラガマフィン', 'ragd': 'ラグドール', 'rblu': 'ロシアン・ブルー', 'sava': 'サバンナ',
    'sfol': 'スコティッシュ・フォールド', 'srex': 'セルカーク・レックス', 'siam': 'シャム（サイアミーズ）',
    'sibe': 'サイベリアン', 'sing': 'シンガプーラ', 'snow': 'スノーシュー', 'soma': 'ソマリ',
    'sphy': 'スフィンクス', 'tonk': 'トンキニーズ', 'toyg': 'トイガー', 'tang': 'ターキッシュ・アンゴラ',
    'tvan': 'ターキッシュ・バン', 'ycho': 'ヨーク・チョコレート',
}

TEMP = {
    'active': '活発', 'energetic': '精力的', 'independent': '独立心が強い', 'intelligent': '賢い',
    'gentle': '穏やか', 'affectionate': '愛情深い', 'social': '社交的', 'playful': '遊び好き',
    'interactive': 'よく構ってほしがる', 'lively': '元気', 'sensitive': '繊細', 'curious': '好奇心旺盛',
    'easy going': 'おっとり', 'easygoing': 'おっとり', 'calm': '落ち着いている', 'loyal': '忠実',
    'sensible': '分別がある', 'agile': '機敏', 'fun-loving': '遊び好き', 'relaxed': 'のんびり',
    'friendly': '友好的', 'alert': '警戒心がある', 'demanding': '甘えん坊', 'dependent': '甘えん坊',
    'patient': '忍耐強い', 'mischievous': 'いたずら好き', 'tenacious': '粘り強い', 'sweet': '優しい',
    'devoted': '献身的', 'talkative': 'よく鳴く', 'warm': '温和', 'expressive': '表情豊か',
    'trainable': 'しつけやすい', 'inquisitive': '探究心がある', 'sociable': '社交的', 'clever': '利口',
    'highly intelligent': 'とても賢い', 'quiet': '静か', 'peaceful': '穏やか', 'shy': '内気',
    'outgoing': '物おじしない', 'adventurous': '冒険好き', 'sweet-tempered': '優しい気質',
    'highly interactive': 'とても人懐っこい', 'loving': '愛情深い', 'adaptable': '順応性が高い',
}

def translate_temps(raw):
    out = []
    for tok in raw.split(','):
        t = tok.strip()
        if not t:
            continue
        ja = TEMP.get(t.lower(), t)
        if ja not in out:
            out.append(ja)
    return out

def lifespan_ja(raw):
    parts = [p.strip() for p in raw.split('-')]
    if len(parts) == 2:
        return f"{parts[0]}〜{parts[1]}年"
    return f"{raw}年"

data = []
for b in breeds:
    cc = b.get('country_code', '')
    if cc not in COORD:
        continue
    lat, lng, origin_ja = COORD[cc]
    temps = translate_temps(b.get('temperament', ''))
    ls = lifespan_ja(b.get('life_span', ''))
    top3 = '、'.join(temps[:3]) if temps else '不明'
    desc = f"{origin_ja}原産の猫種。気質は{top3}。寿命は約{ls}。"
    data.append({
        'id': b['id'],
        'name': NAME_JA.get(b['id'], b['name']),
        'nameEn': b['name'],
        'origin': origin_ja,
        'lat': lat,
        'lng': lng,
        'lifespan': ls,
        'temperament': temps,
        'description': desc,
    })

data.sort(key=lambda x: x['name'])
breeds_json = json.dumps(data, ensure_ascii=False, indent=6)

html = '''<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>猫種ワールドグローブ</title>
  <style>
    html, body { margin: 0; height: 100%; background: #0b1021; overflow: hidden; font-family: system-ui, sans-serif; }
    #globe { width: 100vw; height: 100vh; }
    #search-bar { position: fixed; top: 16px; left: 16px; z-index: 10; }
    #search-input { width: 240px; padding: 10px 14px; border-radius: 24px; border: none; background: rgba(16,22,46,0.9); color: #f0f3ff; font-size: 14px; outline: none; box-shadow: 0 2px 12px rgba(0,0,0,.3); }
    #search-input::placeholder { color: #9fb0e0; }
    #breed-count { margin-top: 8px; font-size: 12px; color: #9fb0e0; padding-left: 4px; }
    .panel { position: fixed; top: 0; right: 0; width: 340px; max-width: 90vw; height: 100%; background: rgba(16,22,46,0.96); color: #f0f3ff; box-sizing: border-box; padding: 24px; overflow-y: auto; transform: translateX(0); transition: transform .3s ease; box-shadow: -4px 0 24px rgba(0,0,0,.4); }
    .panel.hidden { transform: translateX(100%); }
    .panel h2 { margin: 12px 0 0; }
    #panel-name-en { color: #9fb0e0; margin: 2px 0 12px; font-size: 14px; }
    .panel-photo { width: 100%; height: 200px; border-radius: 12px; background: #1b2347 center/cover no-repeat; display: flex; align-items: center; justify-content: center; color: #9fb0e0; font-size: 13px; }
    .panel dl { display: grid; grid-template-columns: auto 1fr; gap: 4px 12px; margin: 12px 0; font-size: 14px; }
    .panel dt { color: #9fb0e0; }
    #panel-close { position: absolute; top: 12px; right: 16px; background: none; border: none; color: #f0f3ff; font-size: 28px; line-height: 1; cursor: pointer; padding: 4px 8px; }
    @media (max-width: 600px) {
      .panel { width: 100%; max-width: 100%; height: auto; max-height: 72vh; top: auto; bottom: 0; left: 0; padding: 20px 20px 32px; border-radius: 18px 18px 0 0; transform: translateY(0); box-shadow: 0 -4px 24px rgba(0,0,0,.5); }
      .panel.hidden { transform: translateY(100%); }
      .panel h2 { margin-top: 8px; }
      .panel-photo { height: 180px; }
      #search-input { width: calc(100vw - 32px); max-width: 360px; box-sizing: border-box; }
    }
  </style>
  <script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/globe.gl@2.32.0/dist/globe.gl.min.js"></script>
</head>
<body>
  <div id="search-bar">
    <input id="search-input" list="breed-list" placeholder="猫種を検索…" autocomplete="off" />
    <datalist id="breed-list"></datalist>
    <div id="breed-count"></div>
  </div>
  <div id="globe"></div>
  <aside id="panel" class="panel hidden">
    <button id="panel-close" aria-label="閉じる">×</button>
    <div id="panel-photo" class="panel-photo"></div>
    <h2 id="panel-name"></h2>
    <p id="panel-name-en"></p>
    <dl id="panel-meta"></dl>
    <p id="panel-desc"></p>
  </aside>
  <script>
    const BREEDS = __BREEDS__;

    // 同一座標に複数猫種が重なってクリックできなくなるのを防ぐため、円状に少し散らす。
    const coordGroups = {};
    BREEDS.forEach(b => {
      const key = b.lat.toFixed(1) + ',' + b.lng.toFixed(1);
      (coordGroups[key] || (coordGroups[key] = [])).push(b);
    });
    Object.values(coordGroups).forEach(group => {
      if (group.length < 2) return;
      const baseLat = group[0].lat, baseLng = group[0].lng;
      const radius = 1.6; // 度
      const lngScale = 1 / Math.max(0.25, Math.cos(baseLat * Math.PI / 180));
      group.forEach((b, i) => {
        const ang = (2 * Math.PI * i) / group.length;
        const ring = 1 + Math.floor(i / 12) * 0.6; // 多い国は二重・三重の円に
        b.lat = baseLat + radius * ring * Math.sin(ang);
        b.lng = baseLng + radius * ring * Math.cos(ang) * lngScale;
      });
    });

    const el = document.getElementById('globe');
    const dims = () => {
      const r = el.getBoundingClientRect();
      return {
        w: r.width || window.innerWidth || document.documentElement.clientWidth || 800,
        h: r.height || window.innerHeight || document.documentElement.clientHeight || 600
      };
    };
    const d0 = dims();
    // タッチ端末ではマーカーを大きくしてタップしやすくする
    const coarsePointer = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
    const world = Globe()
      (el)
      .globeImageUrl('https://unpkg.com/three-globe@2.31.0/example/img/earth-blue-marble.jpg')
      .backgroundColor('#0b1021')
      .width(d0.w)
      .height(d0.h)
      .pointsData(BREEDS)
      .pointLat(d => d.lat)
      .pointLng(d => d.lng)
      .pointColor(() => '#ff8ab0')
      .pointAltitude(0.015)
      .pointRadius(coarsePointer ? 0.5 : 0.3)
      .pointLabel(d => `${d.name}（${d.nameEn}）`);
    world.controls().autoRotate = true;
    world.controls().autoRotateSpeed = 0.6;
    const resize = () => {
      const d = dims();
      world.width(d.w).height(d.h);
    };
    window.addEventListener('resize', resize);
    if (window.ResizeObserver) {
      new ResizeObserver(resize).observe(el);
    }
    requestAnimationFrame(resize);
    setTimeout(resize, 200);

    const panel = document.getElementById('panel');
    document.getElementById('panel-close').addEventListener('click', () => panel.classList.add('hidden'));

    function renderMeta(d) {
      const dl = document.getElementById('panel-meta');
      dl.replaceChildren();
      const rows = [
        ['出身地', d.origin],
        ['寿命', d.lifespan],
        ['気質', Array.isArray(d.temperament) ? d.temperament.join('、') : ''],
      ];
      for (const [label, value] of rows) {
        if (!value) continue;
        const dt = document.createElement('dt');
        dt.textContent = label;
        const dd = document.createElement('dd');
        dd.textContent = value;
        dl.append(dt, dd);
      }
    }

    let photoSeq = 0;
    async function loadPhoto(breed) {
      const seq = ++photoSeq; // 連続クリック時に古い結果で上書きしないためのトークン
      const box = document.getElementById('panel-photo');
      box.style.backgroundImage = '';
      box.textContent = '写真を読み込み中…';
      try {
        const res = await fetch(`https://api.thecatapi.com/v1/images/search?breed_ids=${breed.id}&limit=1`);
        if (seq !== photoSeq) return;
        if (!res.ok) throw new Error('HTTP ' + res.status);
        const data = await res.json();
        if (seq !== photoSeq) return;
        if (Array.isArray(data) && data.length && data[0].url) {
          const url = data[0].url;
          const img = new Image();
          img.onload = () => {
            if (seq !== photoSeq) return;
            box.textContent = '';
            box.style.backgroundImage = `url("${url}")`;
          };
          img.onerror = () => { if (seq === photoSeq) box.textContent = '写真を読み込めませんでした'; };
          img.src = url;
        } else {
          box.textContent = '写真が見つかりませんでした';
        }
      } catch (e) {
        if (seq === photoSeq) box.textContent = '写真を読み込めませんでした';
      }
    }

    function showBreed(d) {
      document.getElementById('panel-name').textContent = d.name;
      document.getElementById('panel-name-en').textContent = d.nameEn;
      document.getElementById('panel-desc').textContent = d.description || '';
      renderMeta(d);
      loadPhoto(d);
      panel.classList.remove('hidden');
      world.controls().autoRotate = false;
      world.pointOfView({ lat: d.lat, lng: d.lng, altitude: 1.6 }, 800);
    }

    world.onPointClick(showBreed);

    const datalist = document.getElementById('breed-list');
    BREEDS.forEach(b => {
      const opt = document.createElement('option');
      opt.value = b.name;
      datalist.appendChild(opt);
    });
    document.getElementById('breed-count').textContent = `全${BREEDS.length}猫種を表示中`;

    document.getElementById('search-input').addEventListener('change', (e) => {
      const v = e.target.value.trim();
      const match = BREEDS.find(b => b.name === v || b.nameEn.toLowerCase() === v.toLowerCase());
      if (match) showBreed(match);
    });
  </script>
</body>
</html>
'''

html = html.replace('__BREEDS__', breeds_json)
open('/Users/nagiren/agent/cat-globe/index.html', 'w').write(html)
print('wrote index.html with', len(data), 'breeds')
