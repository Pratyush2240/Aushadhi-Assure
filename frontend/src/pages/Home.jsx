import { Link } from 'react-router-dom'
import { useEffect, useState } from 'react'
import Button from '../components/ui/Button'

export default function Home() {
  const [isVisible, setIsVisible] = useState(false)
  
  useEffect(() => {
    setIsVisible(true)
  }, [])
  
  return (
    <div className="relative overflow-hidden">
      {/* Hero Background Pattern */}
      <div className="absolute inset-0 hero-pattern opacity-30"></div>
      
      {/* Main Hero Section */}
      <section className="container-page section relative">
        <div className="grid lg:grid-cols-2 items-center gap-12 lg:gap-16">
          {/* Left Content */}
          <div className={`space-y-8 animate-on-scroll ${isVisible ? 'visible' : ''}`}>
            <div className="space-y-6">
              <div className="inline-flex items-center px-4 py-2 rounded-full bg-gradient-to-r from-accent-50 to-sage-50 border border-accent-100 text-sm font-medium text-accent-700">
                <span className="w-2 h-2 bg-accent-400 rounded-full mr-2 animate-pulse"></span>
                Advanced E-Tongue Technology
              </div>
              
              <h1 className="text-4xl md:text-5xl lg:text-6xl font-bold leading-tight">
                <span className="gradient-text">Herbal Taste</span>
                <br />
                <span className="text-stone-800">Signature Analysis</span>
              </h1>
              
              <p className="text-lg text-stone-600 leading-relaxed max-w-lg">
                Discover the molecular fingerprints of herbs through cutting-edge E-Tongue technology. 
                Analyze taste signatures with precision and explore comprehensive test results in our 
                intuitive, research-grade platform.
              </p>
            </div>
            
            {/* CTA Buttons */}
            <div className="flex flex-col sm:flex-row items-start gap-4">
              <Link to="/herbs" className="btn-primary group">
                <span>Explore Herb Database</span>
                <svg className="w-4 h-4 ml-2 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7l5 5m0 0l-5 5m5-5H6" />
                </svg>
              </Link>
              <Link to="/results" className="btn-secondary group">
                <svg className="w-4 h-4 mr-2 group-hover:scale-110 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
                View Test Results
              </Link>
            </div>
            
            {/* Stats */}
            <div className="flex items-center gap-8 pt-4">
              <div className="text-center">
                <div className="text-2xl font-bold text-accent-600">500+</div>
                <div className="text-sm text-stone-500">Herb Samples</div>
              </div>
              <div className="text-center">
                <div className="text-2xl font-bold text-sage-600">1000+</div>
                <div className="text-sm text-stone-500">Test Results</div>
              </div>
              <div className="text-center">
                <div className="text-2xl font-bold text-accent-600">99.9%</div>
                <div className="text-sm text-stone-500">Accuracy</div>
              </div>
            </div>
          </div>
          
          {/* Right Visual */}
          <div className={`relative animate-on-scroll ${isVisible ? 'visible' : ''}`} style={{ animationDelay: '200ms' }}>
            <div className="relative">
              {/* Main Card */}
              <div className="card-surface-elevated p-8 animate-float">
                <div className="space-y-6">
                  {/* Header */}
                  <div className="flex items-center justify-between">
                    <h3 className="text-lg font-semibold text-stone-800">Live Analysis</h3>
                    <div className="flex items-center gap-2">
                      <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
                      <span className="text-sm text-stone-500">Online</span>
                    </div>
                  </div>
                  
                  {/* Visual Chart Area */}
                  <div className="aspect-video rounded-xl bg-gradient-to-br from-accent-50 via-white to-sage-50 border border-accent-100/50 relative overflow-hidden">
                    <div className="absolute inset-0 bg-gradient-to-tr from-transparent via-white/20 to-transparent"></div>
                    <div className="relative h-full flex items-center justify-center">
                      <div className="text-center space-y-3">
                        <div className="w-16 h-16 mx-auto bg-gradient-to-br from-accent-400 to-sage-400 rounded-2xl flex items-center justify-center shadow-lg">
                          <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                          </svg>
                        </div>
                        <div>
                          <p className="font-medium text-stone-700">Interactive Taste Visualization</p>
                          <p className="text-sm text-stone-500">Real-time sensor data & analysis</p>
                        </div>
                      </div>
                    </div>
                    
                    {/* Floating Elements */}
                    <div className="absolute top-4 left-4 w-3 h-3 bg-accent-400/60 rounded-full animate-ping"></div>
                    <div className="absolute bottom-6 right-6 w-2 h-2 bg-sage-400/60 rounded-full animate-pulse"></div>
                  </div>
                  
                  {/* Bottom Info */}
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-stone-600">Powered by ML algorithms</span>
                    <div className="flex items-center gap-1 text-accent-600">
                      <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                      </svg>
                      <span className="font-medium">AI Enhanced</span>
                    </div>
                  </div>
                </div>
              </div>
              
              {/* Floating accent elements */}
              <div className="absolute -top-4 -right-4 w-24 h-24 bg-gradient-to-br from-accent-200/40 to-sage-200/40 rounded-full blur-xl"></div>
              <div className="absolute -bottom-6 -left-6 w-32 h-32 bg-gradient-to-tr from-sage-200/30 to-accent-200/30 rounded-full blur-2xl"></div>
            </div>
          </div>
        </div>
      </section>
      
      {/* Features Preview */}
      <section className="container-page py-16">
        <div className="text-center space-y-4 mb-12">
          <h2 className="text-3xl font-bold text-stone-800">Comprehensive Analysis Platform</h2>
          <p className="text-stone-600 max-w-2xl mx-auto">Everything you need for herbal taste signature research and analysis</p>
        </div>
        
        <div className="grid md:grid-cols-3 gap-8">
          {[
            {
              icon: "🌿",
              title: "Herb Database",
              description: "Extensive collection of documented herbs with detailed taste profiles and molecular signatures.",
              link: "/herbs"
            },
            {
              icon: "📊",
              title: "Test Results",
              description: "Comprehensive analysis results with interactive charts and downloadable reports.",
              link: "/results"
            },
            {
              icon: "🔬",
              title: "Research Tools",
              description: "Advanced analytics and comparison tools for in-depth herbal research and discovery.",
              link: "/about"
            }
          ].map((feature, index) => (
            <Link 
              key={index}
              to={feature.link}
              className={`card-surface-elevated p-6 group hover:scale-105 animate-on-scroll ${isVisible ? 'visible' : ''}`}
              style={{ animationDelay: `${400 + index * 100}ms` }}
            >
              <div className="text-center space-y-4">
                <div className="text-4xl">{feature.icon}</div>
                <h3 className="text-xl font-semibold text-stone-800 group-hover:text-accent-600 transition-colors">
                  {feature.title}
                </h3>
                <p className="text-stone-600 leading-relaxed">{feature.description}</p>
                <div className="flex items-center justify-center text-accent-600 group-hover:translate-x-1 transition-transform">
                  <span className="text-sm font-medium">Learn more</span>
                  <svg className="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7l5 5m0 0l-5 5m5-5H6" />
                  </svg>
                </div>
              </div>
            </Link>
          ))}
        </div>
      </section>
    </div>
  )
}


