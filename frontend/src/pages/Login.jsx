import React, {useState} from 'react'
import axios from 'axios'

export default function Login(){
  const [u,setU]=useState('admin')
  const [p,setP]=useState('admin')
  const [m,setM]=useState('')
  const api = import.meta.env.VITE_API_BASE || 'http://localhost:8000'
  const submit = async (e)=>{
    e.preventDefault()
    try{
      const r = await axios.post(`${api}/api/auth/login/`, {username: u, password: p})
      localStorage.setItem('token', r.data.access)
      location.href='/app'
    }catch(err){ setM('Identifiants invalides') }
  }
  return (
    <div className="min-h-screen grid place-items-center">
      <div className="w-full max-w-md bg-white shadow-xl rounded-2xl p-8">
        <h1 className="text-2xl font-bold mb-6">Connexion CASHMIR</h1>
        <form onSubmit={submit} className="space-y-4">
          <input className="w-full border rounded-xl p-3" value={u} onChange={e=>setU(e.target.value)} placeholder="Nom d’utilisateur"/>
          <input type="password" className="w-full border rounded-xl p-3" value={p} onChange={e=>setP(e.target.value)} placeholder="Mot de passe"/>
          <button className="w-full rounded-2xl p-3 bg-black text-white">Se connecter</button>
        </form>
        {m && <p className="text-red-600 mt-3">{m}</p>}
      </div>
    </div>
  )
}
