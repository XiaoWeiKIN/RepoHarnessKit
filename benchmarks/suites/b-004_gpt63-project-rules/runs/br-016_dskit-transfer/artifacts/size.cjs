const fs=require('fs'), mod=process.argv[2]||'tiktoken',tk=require(mod),enc=tk.get_encoding('o200k_base')
const out={encoder:'o200k_base',version:require(mod+'/package.json').version}
for(const [key,file] of Object.entries({B:'lite.txt',C:'project.txt',D:'project.txt'})){
 const txt=fs.readFileSync(file,'utf8')
 out[key]={bytes:Buffer.byteLength(txt),tokens:enc.encode(txt).length}
}
fs.writeFileSync('size.json',JSON.stringify(out,null,2)+'\n')
enc.free()
