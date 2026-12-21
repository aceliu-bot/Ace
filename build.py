"""Builds index.html (中文) and en/index.html (English) from template.html."""
import html, io, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://aceliu-bot.github.io/Ace/'  # where the pages are served

LANGS = {
    'zh': dict(out='index.html', root='', htmllang='zh-CN',
               title='Ace 软件合集 · AceCheck · AceView · AcePlayer · AceZIP',
               desc='四款免费、轻巧的桌面软件：AceCheck 素材规格检查、AceView 看图、AcePlayer 视频播放、AceZIP 压缩解压。点开即可下载。',
               ogtitle='Ace 软件合集 · 四款免费、轻巧的桌面软件',
               ogdesc='AceCheck 素材检查 · AceView 看图 · AcePlayer 视频播放 · AceZIP 压缩解压，点开即可下载。',
               cover='cover_zh.png', other='en/', otherlabel='English'),
    'en': dict(out='en/index.html', root='../', htmllang='en',
               title='The Ace apps · AceCheck · AceView · AcePlayer · AceZIP',
               desc='Four free, lightweight desktop apps: AceCheck media spec checker, AceView image viewer, AcePlayer video player and AceZIP archiver. Tap to download.',
               ogtitle='The Ace apps · four free, lightweight desktop apps',
               ogdesc='AceCheck spec checker · AceView image viewer · AcePlayer video player · AceZIP archiver. Tap to download.',
               cover='cover_en.png', other='../', otherlabel='中文'),
}

tpl = io.open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()

for lang, v in LANGS.items():
    s = tpl
    for k, val in v.items():
        s = s.replace('{{%s}}' % k, val)
    s = s.replace('{{base}}', BASE)
    # Fill each translatable element with its language's text, drop the pairs.
    def fill(m):
        tag, attrs, _old = m.group(1), m.group(2), m.group(3)
        text = re.search(r'data-%s="([^"]*)"' % lang, attrs).group(1)
        attrs = re.sub(r'\s*data-(zh|en)="[^"]*"', '', attrs)
        return '<%s%s>%s</%s>' % (tag, attrs, html.unescape(text) if '&lt;' in text else text, tag)
    s = re.sub(r'<(\w+)([^>]*\sdata-zh="[^"]*"[^>]*)>(.*?)</\1>', fill, s, flags=re.S)
    def fill_html(m):
        tag, attrs = m.group(1), m.group(2)
        body = html.unescape(re.search(r'data-%s-html="([^"]*)"' % lang, attrs).group(1))
        attrs = re.sub(r'\s*data-(zh|en)-html="[^"]*"', '', attrs)
        return '<%s%s>%s</%s>' % (tag, attrs, body, tag)
    s = re.sub(r'<(\w+)([^>]*\sdata-zh-html="[^"]*"[^>]*)>(.*?)</\1>', fill_html, s, flags=re.S)
    assert 'data-zh' not in s and 'data-en' not in s and '{{' not in s, lang
    out = os.path.join(HERE, v['out'])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    io.open(out, 'w', encoding='utf-8', newline='\n').write(s)
    print('wrote', v['out'])
