// © 2026 JadeDing395 · Game Ops. Only user-initiated, one-off reads.
importScripts('read.js')
const running=new Set()
async function runIn(tabId,func,...args){
  let timer
  try{
    const [frame]=await Promise.race([
      chrome.scripting.executeScript({target:{tabId},func,args}),
      new Promise((_,reject)=>{timer=setTimeout(()=>reject(Error('等待页面超时')),4500)})
    ])
    return frame.result
  }finally{clearTimeout(timer)}
}
function dashboard(request,reply) {
  const el=document.querySelector('dialog[open] #xhs-link')
  if(!el||location.hostname!=='127.0.0.1'||el.dataset.request!==request)return false
  el.dispatchEvent(new CustomEvent('game-ops-read',{detail:JSON.stringify(reply)}))
  return true
}
async function read(tabId,mode,limit,board,request){
  const deadline=Date.now()+limit*1500
  let previous=''
  for(let i=0;i<limit && Date.now()<deadline;i++){
    await new Promise(resolve=>setTimeout(resolve,1200))
    if(i%4===0 && !await runIn(board,dashboard,request,{message:'等待小红书页面加载。请在新标签页完成登录，保留本窗口。'}))throw Error()
    if(!await chrome.tabs.get(tabId).catch(()=>null))throw Error()
    const data=await runIn(tabId,readCreator,mode).catch(()=>null)
    const serial=JSON.stringify(data)
    if(data&&previous===serial)return data
    previous=serial
  }
  throw Error()
}
async function beginSync(tab){
  const board=tab.id
  if(running.has(board))return
  const warn=async text=>{
    await chrome.action.setBadgeText({tabId:board,text:'!'})
    await chrome.action.setTitle({tabId:board,title:text})
  }
  if(!/^http:\/\/127\.0\.0\.1:\d+\/[\w-]{32}(?:\/board)?(?:#.*)?$/.test(tab.url||''))return warn(chrome.i18n.getMessage('openBoard'))
  running.add(board)
  let request
  try{
    const info=await runIn(board,()=>({...document.querySelector('dialog[open] #xhs-link')?.dataset}))
    request=info.request
    if(!request||!['tools','social'].includes(info.mode))return warn(chrome.i18n.getMessage('selectSource'))
    await chrome.action.setBadgeText({tabId:board,text:''})
    const home='https://creator.xiaohongshu.com/new/home'
    const child=await chrome.tabs.create({url:home,openerTabId:board,windowId:tab.windowId})
    const tools=info.mode==='tools'
    let data=await read(child.id,tools?'identity':'social',150,board,request)
    if(tools){
      await chrome.tabs.update(child.id,{url:'https://creator.xiaohongshu.com/new/red-app'})
      const list=await read(child.id,'tools',22,board,request)
      await chrome.tabs.update(child.id,{url:home})
      const check=await read(child.id,'identity',22,board,request)
      if(check.account!==data.account)throw Error()
      data.rows=list.rows
    }
    if(await runIn(board,dashboard,request,{data}))await chrome.tabs.update(board,{active:true})
  }catch{
    if(request){
      await runIn(board,dashboard,request,{error:'未能核对账号或读取完整字段。请检查登录、统计周期或已发布小工具，再点扩展重试。旧数据未变。'}).catch(()=>{})
      await chrome.tabs.update(board,{active:true}).catch(()=>{})
    }
  }finally{running.delete(board)}
}
chrome.action.onClicked.addListener(beginSync)
