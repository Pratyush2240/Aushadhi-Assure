import { Link, useLocation } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { useState } from 'react'
import logo from '../assets/WhatsApp Image 2025-09-18 at 20.43.38_a16dd7fd.jpg'

export default function Navbar() {
  const { user, logout } = useAuth()
  const location = useLocation()
  const [isMenuOpen, setIsMenuOpen] = useState(false)
  
  const isActiveLink = (path) => location.pathname === path
  
  return (
    <header className="sticky top-0 z-50 glass-effect border-b border-white/20 shadow-soft backdrop-blur-lg">
      <nav className="container-page py-4 flex items-center justify-between">
        
        {/* Logo + Brand */}
        <Link to="/" className="flex items-center gap-3 group">
          <div className="relative">
            <img 
              src={logo} 
              alt="Aushadhi Assure Logo" 
              className="h-10 w-10 object-contain rounded-full ring-2 ring-white/20 group-hover:ring-accent-300/40 transition-all duration-300 group-hover:scale-105"
            />
            <div className="absolute inset-0 rounded-full bg-gradient-to-tr from-accent-400/20 to-sage-400/20 opacity-0 group-hover:opacity-100 transition-opacity duration-300"></div>
          </div>
          <div className="flex flex-col">
            <span className="text-xl font-bold bg-gradient-to-r from-stone-800 to-stone-600 bg-clip-text text-transparent group-hover:from-accent-700 group-hover:to-sage-700 transition-all duration-300">
              Aushadhi Assure
            </span>
            <span className="text-xs text-stone-500 -mt-1">E-Tongue Analytics</span>
          </div>
        </Link>

        {/* Desktop Navigation */}
        <div className="hidden md:flex items-center gap-8">
          {[
            { path: '/herbs', label: 'Herbs' },
            { path: '/results', label: 'Test Results' },
            { path: '/about', label: 'About' }
          ].map(({ path, label }) => (
            <Link 
              key={path}
              to={path} 
              className={`relative py-2 px-1 text-sm font-medium transition-all duration-200 group ${
                isActiveLink(path) 
                  ? 'text-accent-600' 
                  : 'text-stone-600 hover:text-accent-600'
              }`}
            >
              {label}
              <span className={`absolute bottom-0 left-0 h-0.5 bg-gradient-to-r from-accent-400 to-sage-400 transition-all duration-300 ${
                isActiveLink(path) ? 'w-full' : 'w-0 group-hover:w-full'
              }`}></span>
            </Link>
          ))}
        </div>

        {/* Auth Section */}
        <div className="flex items-center gap-3">
          {user ? (
            <>
              <Link 
                to="/dashboard" 
                className={`hidden md:inline-flex items-center px-3 py-1.5 text-sm font-medium transition-all duration-200 ${
                  isActiveLink('/dashboard')
                    ? 'text-accent-600'
                    : 'text-stone-600 hover:text-accent-600'
                }`}
              >
                Dashboard
              </Link>
              <button 
                onClick={logout} 
                className="btn-muted text-sm px-4 py-2 hover:bg-red-50 hover:text-red-600 hover:border-red-200"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link 
                to="/login" 
                className="btn-ghost text-sm px-4 py-2"
              >
                Login
              </Link>
              <Link 
                to="/register" 
                className="btn-primary text-sm px-4 py-2"
              >
                Get Started
              </Link>
            </>
          )}
          
          {/* Mobile menu button */}
          <button 
            onClick={() => setIsMenuOpen(!isMenuOpen)}
            className="md:hidden p-2 rounded-lg hover:bg-white/10 transition-colors"
          >
            <svg className="w-5 h-5 text-stone-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              {isMenuOpen ? (
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              ) : (
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
              )}
            </svg>
          </button>
        </div>
      </nav>
      
      {/* Mobile Menu */}
      {isMenuOpen && (
        <div className="md:hidden border-t border-white/20 bg-white/90 backdrop-blur-lg animate-slide-up">
          <div className="container-page py-4 space-y-3">
            {[
              { path: '/herbs', label: 'Herbs' },
              { path: '/results', label: 'Test Results' },
              { path: '/about', label: 'About' }
            ].map(({ path, label }) => (
              <Link 
                key={path}
                to={path} 
                onClick={() => setIsMenuOpen(false)}
                className={`block py-2 px-3 rounded-lg text-sm font-medium transition-all duration-200 ${
                  isActiveLink(path) 
                    ? 'bg-accent-50 text-accent-600 border border-accent-200' 
                    : 'text-stone-600 hover:bg-stone-50 hover:text-stone-800'
                }`}
              >
                {label}
              </Link>
            ))}
            {user && (
              <Link 
                to="/dashboard"
                onClick={() => setIsMenuOpen(false)}
                className={`block py-2 px-3 rounded-lg text-sm font-medium transition-all duration-200 ${
                  isActiveLink('/dashboard') 
                    ? 'bg-accent-50 text-accent-600 border border-accent-200' 
                    : 'text-stone-600 hover:bg-stone-50 hover:text-stone-800'
                }`}
              >
                Dashboard
              </Link>
            )}
          </div>
        </div>
      )}
    </header>
  )
}
