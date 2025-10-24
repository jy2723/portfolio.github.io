import { useEffect, useState } from 'react'
import './App.css'

type Link = { label: string; url: string }
type ExperienceItem = {
  company: string
  role: string
  location: string
  start: string
  end: string
  bullets: string[]
}
type EducationItem = {
  institution: string
  location: string
  degree: string
  start: string
  end: string
  details?: string
}
type ProjectItem = { title: string; bullets: string[] }
type PublicationItem = { title: string; role: string; year: string; bullets: string[] }
type Resume = {
  name: string
  location: string
  phone: string
  email: string
  links: Link[]
  summary?: string
  skills: string[]
  experience: ExperienceItem[]
  education: EducationItem[]
  projects: ProjectItem[]
  publications: PublicationItem[]
}

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

function App() {
  const [resume, setResume] = useState<Resume | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    async function fetchResume() {
      try {
        setLoading(true)
        const res = await fetch(`${API_BASE}/api/resume`)
        if (!res.ok) throw new Error(`Failed to load: ${res.status}`)
        const data = (await res.json()) as Resume
        setResume(data)
      } catch (err: unknown) {
        const message = err instanceof Error ? err.message : 'Unknown error'
        setError(message)
      } finally {
        setLoading(false)
      }
    }
    fetchResume()
  }, [])

  if (loading) return <div className="page">Loading…</div>
  if (error) return <div className="page error">{error}</div>
  if (!resume) return <div className="page">No data</div>

  return (
    <div className="page">
      <header className="header">
        <div className="brand">{resume.name}</div>
        <nav className="nav">
          <a href="#experience">Experience</a>
          <a href="#projects">Projects</a>
          <a href="#skills">Skills</a>
          <a href="#education">Education</a>
          <a href="#publications">Publications</a>
          <a href="#contact">Contact</a>
        </nav>
      </header>

      <section className="hero">
        <h1>{resume.name}</h1>
        <p className="subtitle">{resume.summary}</p>
        <div className="links">
          {resume.links.map((l) => (
            <a key={l.url} href={l.url} target="_blank" rel="noreferrer">
              {l.label}
            </a>
          ))}
          <span>
            {resume.location} • {resume.phone} • {resume.email}
          </span>
        </div>
      </section>

      <section id="experience" className="section">
        <h2>Professional Experience</h2>
        {resume.experience.map((exp) => (
          <div key={`${exp.company}-${exp.start}`} className="card">
            <div className="card-header">
              <div>
                <div className="role">{exp.role}</div>
                <div className="company">{exp.company} • {exp.location}</div>
              </div>
              <div className="dates">{exp.start} — {exp.end}</div>
            </div>
            <ul>
              {exp.bullets.map((b, i) => (
                <li key={i}>{b}</li>
              ))}
            </ul>
          </div>
        ))}
      </section>

      <section id="projects" className="section">
        <h2>Projects</h2>
        <div className="grid">
          {resume.projects.map((p) => (
            <div key={p.title} className="card">
              <div className="card-header">
                <div className="role">{p.title}</div>
              </div>
              <ul>
                {p.bullets.map((b, i) => (
                  <li key={i}>{b}</li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </section>

      <section id="skills" className="section">
        <h2>Technical Skills</h2>
        <div className="tags">
          {resume.skills.map((s) => (
            <span key={s} className="tag">{s}</span>
          ))}
        </div>
      </section>

      <section id="education" className="section">
        <h2>Education</h2>
        {resume.education.map((e) => (
          <div key={e.institution} className="card">
            <div className="card-header">
              <div>
                <div className="role">{e.degree}</div>
                <div className="company">{e.institution} • {e.location}</div>
              </div>
              <div className="dates">{e.start} — {e.end}</div>
            </div>
            {e.details && <p className="details">{e.details}</p>}
          </div>
        ))}
      </section>

      <section id="publications" className="section">
        <h2>Publications</h2>
        {resume.publications.map((pub) => (
          <div key={pub.title} className="card">
            <div className="card-header">
              <div>
                <div className="role">{pub.title}</div>
                <div className="company">{pub.role}</div>
              </div>
              <div className="dates">{pub.year}</div>
            </div>
            <ul>
              {pub.bullets.map((b, i) => (
                <li key={i}>{b}</li>
              ))}
            </ul>
          </div>
        ))}
      </section>

      <section id="contact" className="section">
        <h2>Contact</h2>
        <ContactForm />
      </section>

      <footer className="footer">© {new Date().getFullYear()} {resume.name}</footer>
    </div>
  )
}

function ContactForm() {
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [message, setMessage] = useState('')
  const [status, setStatus] = useState<'idle' | 'sending' | 'sent' | 'error'>('idle')

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault()
    try {
      setStatus('sending')
      const res = await fetch(`${API_BASE}/api/contact`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, email, message }),
      })
      if (!res.ok) throw new Error('Failed to send')
      setStatus('sent')
      setName('')
      setEmail('')
      setMessage('')
    } catch (_) {
      setStatus('error')
    }
  }

  return (
    <form className="card form" onSubmit={onSubmit}>
      <div className="row">
        <input placeholder="Name" value={name} onChange={(e) => setName(e.target.value)} required />
        <input placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} required />
      </div>
      <textarea placeholder="Message" value={message} onChange={(e) => setMessage(e.target.value)} required />
      <button type="submit" disabled={status === 'sending'}>
        {status === 'sending' ? 'Sending…' : 'Send'}
      </button>
      {status === 'sent' && <p className="success">Message sent!</p>}
      {status === 'error' && <p className="error">Something went wrong.</p>}
    </form>
  )
}

export default App
