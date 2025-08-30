import React, {useState} from 'react'
export default function Editor(){
  const [concerne,setConcerne]=useState('')
  const [faits,setFaits]=useState('')
  const [obs,setObs]=useState('')
  const [evalx,setEvalx]=useState('')
  const [sugg,setSugg]=useState('')
  return (
    <div className="max-w-4xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-4">Rédiger une note</h1>
      <div className="space-y-4">
        <input className="w-full border rounded-xl p-3" placeholder="CONCERNE (2 lignes)" value={concerne} onChange={e=>setConcerne(e.target.value)}/>
        <textarea className="w-full border rounded-xl p-3 h-40" placeholder="FAITS (1 page)" value={faits} onChange={e=>setFaits(e.target.value)} />
        <textarea className="w-full border rounded-xl p-3 h-40" placeholder="OBSERVATIONS (1 page)" value={obs} onChange={e=>setObs(e.target.value)} />
        <textarea className="w-full border rounded-xl p-3 h-24" placeholder="EVALUATION (½ page)" value={evalx} onChange={e=>setEvalx(e.target.value)} />
        <textarea className="w-full border rounded-xl p-3 h-24" placeholder="SUGGESTIONS (½ page)" value={sugg} onChange={e=>setSugg(e.target.value)} />
        <div className="flex gap-2">
          <button className="rounded-xl px-4 py-2 bg-gray-200">TERMINER</button>
          <button className="rounded-xl px-4 py-2 bg-black text-white">ENVOYER</button>
        </div>
      </div>
    </div>
  )
}
