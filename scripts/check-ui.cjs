const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('index.html','utf8');
const start=html.indexOf('const SDK_SRC='),end=html.indexOf('const topLoginBtn=',start);
assert(start>0&&end>start,'account loader block found');
async function check({available,stored}){
 const listeners={},winListeners={};let appended=0;
 const auth={getSession:async()=>({data:{session:{user:{id:'test'}}}}),signInWithPassword:async()=>({data:{user:{id:'test'}},error:null}),onAuthStateChange:()=>{}};
 const win=available?{supabase:{createClient:()=>({auth})}}:{};
 const context={window:win,localStorage:{...(stored?{'sb-x-auth-token':'1'}:{})},location:{hash:'',search:''},
  addEventListener:(ev,cb)=>{winListeners[ev]=cb;},
  document:{createElement:()=>({addEventListener:(e,cb)=>listeners[e]=cb}),head:{appendChild:()=>{appended++;}}},
  setTimeout:()=>1,clearTimeout:()=>{},SUPABASE_URL:'https://example.invalid',SUPABASE_PUBLISHABLE_KEY:'test'};
 context.Object=Object;vm.createContext(context);
 vm.runInContext(html.slice(start,end)+';this.client=supabaseClient;',context);
 assert(context.client,'public module continues synchronously');
 if(!stored){
  assert.equal(appended,0,'SDK not requested on page load for anonymous visitors');
  const s=await context.client.auth.getSession();assert.equal(s.data.session,null);
  winListeners.pointerdown();
 }
 if(!available&&listeners.error)listeners.error();
 if(available&&listeners.load)listeners.load();
 const session=await context.client.auth.getSession(),login=await context.client.auth.signInWithPassword({});
 if(available){assert.equal(session.data.session.user.id,'test');assert.equal(login.error,null);}
 else{assert.equal(session.data.session,null);assert.match(login.error.message,/unavailable/);}
}
(async()=>{for(const available of [false,true])for(const stored of [false,true])await check({available,stored});
console.log('PASS: SDK is deferred for anonymous visitors, loads for returning sessions, failures stay contained, ready SDK calls work.');})().catch(e=>{console.error(e);process.exit(1)});
