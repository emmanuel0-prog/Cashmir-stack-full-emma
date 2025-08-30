import React from 'react'
import { Link } from 'react-router-dom'

function Tile({label, to, disabled}){
  return (
    <Link to={disabled ? '#' : to} className={`rounded-2xl p-6 shadow bg-white hover:shadow-lg transition ${disabled ? 'pointer-events-none opacity-50' : ''}`}>
      <div className="text-xl font-semibold">{label}</div>
      <div className="text-sm text-gray-500">Accéder</div>
    </Link>
  )
}

export default function Dashboard(){
  return (
    <div className="min-h-screen p-8">
      <header className="flex items-center justify-between mb-8">
        <h1 className="text-3xl font-bold">Dashboard CASHMIR</h1>
        <div className="space-x-2">
          <button className="rounded-xl px-4 py-2 bg-gray-200">Déverrouiller</button>
          <a href="/login" className="rounded-xl px-4 py-2 bg-black text-white">Déconnexion</a>
        </div>
      </header>
      <div className="grid md:grid-cols-4 gap-6">
        <Tile label="Écrire" to="/editor" />
        <Tile label="Modifier" to="/editor?mode=edit" />
        <Tile label="Lire (3)" to="/app" />
        <Tile label="Upload" to="/app" />
      </div>
    </div>
  )
}
