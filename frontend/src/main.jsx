import React,{useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';
function App(){
 const [tasks,setTasks]=useState([]),[title,setTitle]=useState(''),[status,setStatus]=useState('Connecting to task service…');
 const api=import.meta.env.VITE_API_URL||'http://localhost:4400';
 async function load(){try{const r=await fetch(api+'/api/tasks');if(!r.ok)throw Error();setTasks(await r.json());setStatus('Ready')}catch{setStatus('Task service unavailable (intentional demo defect)')}}
 useEffect(()=>{load()},[]);
 async function add(e){e.preventDefault();if(!title.trim())return;await fetch(api+'/api/tasks',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({title,done:false})});setTitle('');load()}
 return <main><p className="eyebrow">BROKENBUT HONEST · TASK TRACKER</p><h1>Make the next<br/>small thing clear.</h1><p className="status">{status}</p><form onSubmit={add}><input aria-label="Task title" placeholder="Add a task" value={title} onChange={e=>setTitle(e.target.value)}/><button>Add task</button></form><ul>{tasks.map(t=><li key={t.id}>{t.title}</li>)}</ul><small>Backend initialization defect is intentional and documented.</small></main>
}
createRoot(document.getElementById('root')).render(<App/>);
