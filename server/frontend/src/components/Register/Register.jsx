import React, { useState } from 'react';
import './Register.css';

const initialForm = { username: '', firstName: '', lastName: '', email: '', password: '' };

export default function Register() {
  const [form, setForm] = useState(initialForm);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);

  const change = (event) => {
    const { name, value } = event.target;
    setForm((current) => ({ ...current, [name]: value }));
    setError('');
  };

  async function register(event) {
    event.preventDefault();
    setBusy(true);
    setError('');
    setSuccess(false);
    try {
      const tokenResponse = await fetch('/djangoapp/register', { credentials: 'same-origin' });
      if (!tokenResponse.ok) throw new Error('Unable to connect. Please try again.');
      const { csrfToken } = await tokenResponse.json();
      const response = await fetch('/djangoapp/register', {
        method: 'POST',
        credentials: 'same-origin',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrfToken },
        body: JSON.stringify(form),
      });
      const result = await response.json();
      if (!response.ok) throw new Error(result.message || 'Registration failed.');
      setSuccess(true);
      setForm(initialForm);
    } catch (err) {
      setError(err.message || 'Registration failed. Please try again.');
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="register-page">
      <header className="register-header">
        <nav aria-label="Main navigation" className="register-nav">
          <a className="register-brand" href="/">Cars<span>Dealership</span></a>
          <div className="register-links">
            <a href="/">Home</a><a href="/static/About.html">About Us</a><a href="/static/Contact.html">Contact Us</a><a href="/register/" aria-current="page">Register</a>
          </div>
        </nav>
      </header>
      <main className="register-layout">
        <aside className="register-photo"><img src="/static/images/contact-showroom.jpg" alt="Cars displayed in a bright dealership showroom" /><div><h2>Find your next vehicle.</h2><p>Join Cars Dealership to explore dealers and share your experiences.</p></div></aside>
        <section className="register-card" aria-labelledby="register-title">
          <h1 id="register-title">Create your account</h1>
          <p>Register to discover dealerships and share reviews.</p>
          {error && <div className="register-error" role="alert">{error}</div>}
          {success && <div className="register-success" role="status">Your account has been created. You can now sign in.</div>}
          <form onSubmit={register}>
            <label htmlFor="username">Username</label>
            <input id="username" name="username" value={form.username} onChange={change} autoComplete="username" maxLength={150} required />
            <div className="register-names">
              <div><label htmlFor="firstName">First Name</label><input id="firstName" name="firstName" value={form.firstName} onChange={change} autoComplete="given-name" maxLength={150} required /></div>
              <div><label htmlFor="lastName">Last Name</label><input id="lastName" name="lastName" value={form.lastName} onChange={change} autoComplete="family-name" maxLength={150} required /></div>
            </div>
            <label htmlFor="email">Email</label>
            <input id="email" name="email" type="email" value={form.email} onChange={change} autoComplete="email" maxLength={254} required />
            <label htmlFor="password">Password</label>
            <input id="password" name="password" type="password" value={form.password} onChange={change} autoComplete="new-password" minLength={8} maxLength={128} aria-describedby="password-help" required />
            <small id="password-help">Use at least 8 characters and avoid common passwords.</small>
            <button type="submit" disabled={busy}>{busy ? 'Registering…' : 'Register'}</button>
          </form>
          <a className="register-back" href="/">Back to home</a>
        </section>
      </main>
      <footer className="register-footer">Cars Dealership · Full-stack capstone project</footer>
    </div>
  );
}
