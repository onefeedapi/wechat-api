from datetime import datetime
import re


def consume(job, response, state, config):
    for item in response['data']['items']:
        if not re.fullmatch(r'https://mp[.]weixin[.]qq[.]com/s[^ ]*',item.get('url','')):
            raise ValueError('Missing public article URL')
        row = project(item, config)
        if row is not None:
            state['rows'].setdefault(str(item['url']), row)
    page = response['page']
    if page['has_more'] is False:
        return True
    cursor = page['next_cursor']
    if not cursor or cursor in state['seen']:
        raise ValueError('Missing or repeated cursor')
    state['cursor'] = cursor
    state['seen'].append(cursor)
    if page.get('cursor_expires_at'):
        state['expires'] = datetime.fromisoformat(page['cursor_expires_at'].replace('Z', '+00:00')).timestamp()
    return False



NAME = 'wechat-api-rss'
COLUMNS = 'source_id url title published_at '.split()

def plan(c):
    if not re.fullmatch(r'[A-Za-z0-9_-]+',c['id']):
        raise ValueError('Use the public ID as text')
    return [('wechat_mp/accounts/articles/list', {'id':c['id']}, '0.02')]

def project(item, c):
    row = {'source_id':c['id']}
    for key in COLUMNS[1:]:
        row[key] = item.get(key, (item.get('metrics') or {}).get(key))
    return row

def files(folder, state, save):
    from xml.etree.ElementTree import Element, SubElement, tostring
    doc = Element('rss', version='2.0')
    channel = SubElement(doc,'channel')
    SubElement(channel,'title').text = 'WeChat article snapshot'
    SubElement(channel,'link').text = next(iter(state['rows'].values()),{}).get('url','https://mp.weixin.qq.com/')
    SubElement(channel,'description').text = 'Public article links from a single account'
    for row in state['rows'].values():
        item=SubElement(channel,'item')
        SubElement(item,'title').text = row['title'] or row['url']
        for key in ('link','guid'):
            SubElement(item,key).text = row['url']
    save(folder/'feed.xml',tostring(doc,encoding='unicode'))
