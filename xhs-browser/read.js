// © 2026 JadeDing395 · Game Ops. Executes in an isolated world on the creator site.
function readCreator(mode) {
  if (location.origin !== 'https://creator.xiaohongshu.com') return null
  const lines = document.body.innerText.split(/[\n\t]+/).map(x=>x.trim()).filter(Boolean)
  if (mode==='tools') {
    if (!/^\/new\/red-app\/?$/.test(location.pathname)) return null
    const start = lines.lastIndexOf('全部小工具')
    if (start<0) return null
    const rows=[]
    const ids=lines.map((v,i)=>/^AppID\s*[:：]/i.test(v)&&i>start?i:-1).filter(i=>i>=0)
    for(const [n,i] of ids.entries()){
      const id=lines[i].replace(/^AppID\s*[:：]\s*/i,'') || lines[i+1]
      const block=lines.slice(i,(ids[n+1]||lines.length+2)-2)
      if(!block.includes('已发布')) continue
      const title=lines[i-2]
      if(!/^[\w-]{6,80}$/.test(id)||!title||/^(核心数据|全部小工具|V\d.*)$/.test(title)) return null
      const uses=block.join(' ').match(/(?:^|\s)([\d,]+)\s*人使用(?:\s|$)/)
      rows.push({id,title,...(uses?{players:Number(uses[1].replace(/,/g,''))}:{})})
    }
    return rows.length?{rows}:null
  }
  if(!/^\/new\/home\/?$/.test(location.pathname))return null
  const account=lines.join('\n').match(/(?:^|\n)小红书(?:账号|号)\s*[:：]\s*([\w.-]{2,64})(?=\s|$)/)?.[1]
  if(!account)return null
  if(mode==='identity')return {account}
  const start=lines.indexOf('笔记数据总览')
  if(start<0)return null
  const section=lines.slice(start, start+75).join('\n').split('最新笔记')[0]
  const range=section.match(/统计周期\s*((?:\d{4}-)?\d{1,2}-\d{1,2})\s*至\s*((?:\d{4}-)?\d{1,2}-\d{1,2})/)
  if(!range)return null
  const fields={'曝光数':'impressions','观看数':'views','封面点击率':'cover','视频完播率':'completion','点赞数':'likes','评论数':'comments','收藏数':'bookmarks','分享数':'shares','净涨粉':'gained','主页访客':'visits'}
  const values={}, rounded=[]
  for(const [label,key] of Object.entries(fields)){
    const raw=section.match(new RegExp('(?:^|\\n)'+label+'\\s*([+-]?[0-9,.]+)(万|亿|%)?(?=\\s|$)'))
    if(!raw)continue
    const unit=raw[2]||''
    if((key==='cover'||key==='completion')!==(unit==='%'))continue
    const n=Number(raw[1].replace(/,/g,''))
    if(!Number.isFinite(n))continue
    if(unit==='万'||unit==='亿')rounded.push(label)
    values[key]=unit==='%'?n/100:Math.round(n*({'万':1e4,'亿':1e8}[unit]||1))
  }
  if(Object.keys(values).length<2)return null
  return {account,from:range[1],to:range[2],values,rounded}
}
