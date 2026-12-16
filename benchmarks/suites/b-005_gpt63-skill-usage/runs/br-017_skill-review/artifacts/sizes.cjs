const fs=require('fs'),mod=process.argv[2]||'tiktoken',enc=require(mod).get_encoding('o200k_base')
const {index,content}=JSON.parse(fs.readFileSync('guides.json')),count=text=>enc.encode(text).length
const rows={}
for(const [name,paths] of Object.entries(index)){
 const s=content[paths['SKILL.md']]
 rows[name]={entry:count(s),metadata:count(s.split('---')[1]),writing:paths['references/controlled-writing.md']?count(content[paths['references/controlled-writing.md']]):0}
}
fs.writeFileSync('sizes.json', JSON.stringify({encoder:'o200k_base',version:require(mod+'/package.json').version,rows},null,2)+'\n')
enc.free()
