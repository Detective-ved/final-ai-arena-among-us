import { useState } from 'react';
import './landing.css';

export default function LandingPage({ setCurrentView }) {
  const [showLogin, setShowLogin] = useState(false);
  const [showRegister, setShowRegister] = useState(false);
  const [loginForm, setLoginForm] = useState({ email: '', password: '' });
  const [registerForm, setRegisterForm] = useState({
    full_name: '',
    email: '',
    phone: '',
    password: '',
    role: 'user'
  });

  const handleLogin = (e) => {
    e.preventDefault();
    setShowLogin(false);
    setCurrentView('login');
  };

  const handleRegister = (e) => {
    e.preventDefault();
    setShowRegister(false);
    setCurrentView('register');
  };

  const features = [
    {
      icon: '📊',
      iconClass: 'indigo',
      title: 'AI Cost Prediction',
      desc: 'Get instant, accurate cost estimates powered by AI. Our algorithm considers area, location, materials, and market rates.',
      list: ['Real-time material pricing', 'Labor cost estimation', 'Contingency planning']
    },
    {
      icon: '👷',
      iconClass: 'purple',
      title: 'Verified Contractors',
      desc: 'Access a curated marketplace of verified contractors. Compare bids, check reviews, and hire with confidence.',
      list: ['Background verified', 'Portfolio showcase', 'Transparent bidding']
    },
    {
      icon: '📈',
      iconClass: 'blue',
      title: 'Project Tracking',
      desc: 'Monitor progress in real-time. Track milestones, manage resources, and stay on top of your budget.',
      list: ['Daily progress updates', 'Budget monitoring', 'Issue management']
    },
    {
      icon: '✅',
      iconClass: 'green',
      title: 'Resource Optimization',
      desc: 'Optimize worker allocation, equipment scheduling, and material procurement for maximum efficiency.',
      list: ['Smart worker allocation', 'Equipment planning', 'Material scheduling']
    },
    {
      icon: '⭐',
      iconClass: 'orange',
      title: 'Quality Assurance',
      desc: 'Built-in quality checks and inspection workflows ensure your project meets the highest standards.',
      list: ['Phase inspections', 'Quality metrics', 'Compliance tracking']
    },
    {
      icon: '🔄',
      iconClass: 'pink',
      title: 'Risk Management',
      desc: 'AI-powered risk detection identifies potential issues before they become problems.',
      list: ['Early warning system', 'Mitigation suggestions', 'Risk analytics']
    }
  ];

  const steps = [
    {
      num: '01',
      title: 'Create Your Project',
      desc: 'Enter your project details — area, location, requirements, and budget. Our AI instantly analyzes and provides accurate cost estimates.'
    },
    {
      num: '02',
      title: 'Find Contractors',
      desc: 'Browse verified contractors in our marketplace. Compare ratings, portfolios, and quotes to find the perfect match for your project.'
    },
    {
      num: '03',
      title: 'Hire & Plan',
      desc: 'Accept a bid and start planning. Set milestones, allocate resources, and establish timelines — all collaborative and transparent.'
    },
    {
      num: '04',
      title: 'Track & Complete',
      desc: 'Monitor progress in real-time with daily updates, budget tracking, and issue management. Celebrate your completed project!'
    }
  ];

  const testimonials = [
    {
      rating: '★★★★★',
      text: '"BuildAI transformed how we manage projects. The AI cost estimation alone saved us lakhs in budget overruns."',
      name: 'Rajesh Sharma',
      role: 'Homeowner, Mumbai',
      initials: 'RS'
    },
    {
      rating: '★★★★★',
      text: '"The contractor marketplace has been a game-changer. We secured 12 new projects in just 2 months!"',
      name: 'Pradeep Kumar',
      role: 'Contractor, Delhi',
      initials: 'PK'
    },
    {
      rating: '★★★★★',
      text: '"Real-time tracking keeps my clients informed and happy. It\'s reduced our communication overhead by 60%."',
      name: 'Amit Mehta',
      role: 'Builder, Bangalore',
      initials: 'AM'
    }
  ];

  return (
    <div className="landing-page">
      {/* Navigation */}
      <nav className="landing-nav">
        <div className="landing-nav-container">
          <div className="landing-nav-logo" onClick={() => setCurrentView('landing')}>
            <div className="landing-logo-icon">🏗️</div>
            <span className="landing-logo-text">BuildAI</span>
          </div>
          
          <div className="landing-nav-links">
            <span className="landing-nav-link" onClick={() => document.getElementById('features')?.scrollIntoView({ behavior: 'smooth' })}>Features</span>
            <span className="landing-nav-link" onClick={() => document.getElementById('how-it-works')?.scrollIntoView({ behavior: 'smooth' })}>How It Works</span>
            <span className="landing-nav-link" onClick={() => document.getElementById('pricing')?.scrollIntoView({ behavior: 'smooth' })}>Pricing</span>
            <span className="landing-nav-link" onClick={() => document.getElementById('contact')?.scrollIntoView({ behavior: 'smooth' })}>Contact</span>
          </div>
          
          <div className="landing-nav-actions">
            <button className="landing-btn landing-btn-ghost" onClick={() => setShowLogin(true)}>Sign In</button>
            <button className="landing-btn landing-btn-primary" onClick={() => setShowRegister(true)}>Get Started</button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="landing-hero">
        <div className="landing-hero-bg">
          <div className="landing-hero-gradient"></div>
          <div className="landing-hero-grid"></div>
        </div>
        
        <div className="landing-hero-content">
          <div className="landing-hero-text">
            <div className="landing-hero-badge">
              <span className="landing-badge-dot"></span>
              AI-Powered Construction Planning
            </div>
            
            <h1 className="landing-hero-title">
              Build Your Dream
              <br />
              <span className="landing-gradient-text">Smarter & Faster</span>
            </h1>
            
            <p className="landing-hero-subtitle">
              Transform your construction vision into reality with AI-powered cost estimation, 
              verified contractors, and real-time project tracking — all in one powerful platform.
            </p>
            
            <div className="landing-hero-actions">
              <button className="landing-btn landing-btn-primary landing-btn-lg" onClick={() => setShowRegister(true)}>
                Start Free Trial
              </button>
              <button className="landing-btn landing-btn-outline landing-btn-lg" onClick={() => setShowLogin(true)}>
                Watch Demo
              </button>
            </div>
            
            <div className="landing-hero-stats">
              <div className="landing-stat">
                <span className="landing-stat-value">50K+</span>
                <span className="landing-stat-label">Projects Completed</span>
              </div>
              <div className="landing-stat-divider"></div>
              <div className="landing-stat">
                <span className="landing-stat-value">2,500+</span>
                <span className="landing-stat-label">Verified Contractors</span>
              </div>
              <div className="landing-stat-divider"></div>
              <div className="landing-stat">
                <span className="landing-stat-value">98%</span>
                <span className="landing-stat-label">Client Satisfaction</span>
              </div>
            </div>
          </div>
          
          <div className="landing-hero-visual">
            <div className="landing-dashboard-preview">
              <div className="landing-preview-header">
                <div className="landing-preview-dots">
                  <span></span><span></span><span></span>
                </div>
              </div>
              <div className="landing-preview-content">
                <div className="landing-preview-sidebar">
                  <div className="landing-sidebar-item active">🏠</div>
                  <div className="landing-sidebar-item">📞</div>
                  <div className="landing-sidebar-item">📋</div>
                  <div className="landing-sidebar-item">⚙️</div>
                </div>
                <div className="landing-preview-main">
                  <div className="landing-preview-card">
                    <div className="landing-card-header">
                      <span className="landing-card-title">Project Overview</span>
                      <span className="landing-card-badge">In Progress</span>
                    </div>
                    <div className="landing-card-body">
                      <div className="landing-progress-ring">
                        <svg width="100" height="100" viewBox="0 0 100 100">
                          <circle cx="50" cy="50" r="45" strokeWidth="8" fill="none" stroke="#1e293b"/>
                          <circle cx="50" cy="50" r="45" strokeWidth="8" fill="none" stroke="url(#progressGrad)" strokeDasharray="283" strokeDashoffset="70" strokeLinecap="round"/>
                          <defs>
                            <linearGradient id="progressGrad">
                              <stop offset="0%" stopColor="#6366F1"/>
                              <stop offset="100%" stopColor="#8B5CF6"/>
                            </linearGradient>
                          </defs>
                        </svg>
                        <span className="landing-progress-value">75%</span>
                      </div>
                      <div className="landing-card-stats">
                        <div className="landing-mini-stat">
                          <span className="landing-mini-label">Budget</span>
                          <span className="landing-mini-value">₹45,00,000</span>
                        </div>
                        <div className="landing-mini-stat">
                          <span className="landing-mini-label">Days Left</span>
                          <span className="landing-mini-value">42</span>
                        </div>
                      </div>
                    </div>
                  </div>
                  <div className="landing-preview-card small">
                    <div className="landing-mini-chart">
                      <div className="landing-chart-bar" style={{height: '60%'}}></div>
                      <div className="landing-chart-bar" style={{height: '80%'}}></div>
                      <div className="landing-chart-bar" style={{height: '45%'}}></div>
                      <div className="landing-chart-bar" style={{height: '90%'}}></div>
                      <div className="landing-chart-bar active" style={{height: '70%'}}></div>
                    </div>
                    <span className="landing-chart-label">Weekly Progress</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="landing-features">
        <div className="landing-features-container">
          <div className="landing-section-header">
            <span className="landing-section-badge">Features</span>
            <h2 className="landing-section-title">Everything You Need to Build</h2>
            <p className="landing-section-subtitle">
              From AI-powered planning to real-time tracking, we've got you covered at every step of your construction journey.
            </p>
          </div>
          
          <div className="landing-features-grid">
            {features.map((feature, i) => (
              <div key={i} className="landing-feature-card">
                <div className={`landing-feature-icon ${feature.iconClass}`}>{feature.icon}</div>
                <h3 className="landing-feature-title">{feature.title}</h3>
                <p className="landing-feature-desc">{feature.desc}</p>
                <ul className="landing-feature-list">
                  {feature.list.map((item, j) => (
                    <li key={j}>{item}</li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className="landing-how-it-works">
        <div className="landing-how-container">
          <div className="landing-section-header">
            <span className="landing-section-badge">Process</span>
            <h2 className="landing-section-title">How It Works</h2>
            <p className="landing-section-subtitle">
              Get your construction project planned and started in just 4 simple steps
            </p>
          </div>
          
          <div className="landing-steps">
            {steps.map((step, i) => (
              <div key={i} className="landing-step">
                <div className="landing-step-number">{step.num}</div>
                <div className="landing-step-content">
                  <h3>{step.title}</h3>
                  <p>{step.desc}</p>
                </div>
                {i < steps.length - 1 && <div className="landing-step-connector"></div>}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Pricing Section */}
      <section id="pricing" className="landing-pricing">
        <div className="landing-pricing-container">
          <div className="landing-section-header">
            <span className="landing-section-badge">Pricing</span>
            <h2 className="landing-section-title">Simple, Transparent Pricing</h2>
            <p className="landing-section-subtitle">
              Choose the plan that fits your project size. No hidden fees, no surprises.
            </p>
          </div>
          
          <div className="landing-pricing-grid">
            <div className="landing-pricing-card">
              <span className="landing-pricing-name">Starter</span>
              <div className="landing-pricing-price">
                <span className="landing-pricing-currency">₹</span>
                <span className="landing-pricing-amount">4,999</span>
                <span className="landing-pricing-period">/month</span>
              </div>
              <p className="landing-pricing-desc">Perfect for small residential projects up to 1,000 sq ft</p>
              <ul className="landing-pricing-features">
                <li className="included">AI cost estimation</li>
                <li className="included">Up to 3 projects</li>
                <li className="included">Contractor marketplace access</li>
                <li className="included">Basic progress tracking</li>
                <li className="excluded">Resource optimization</li>
                <li className="excluded">Priority support</li>
              </ul>
              <button className="landing-btn landing-btn-outline landing-btn-full" onClick={() => setShowRegister(true)}>Get Started</button>
            </div>
            
            <div className="landing-pricing-card featured">
              <div className="landing-featured-badge">Most Popular</div>
              <span className="landing-pricing-name">Professional</span>
              <div className="landing-pricing-price">
                <span className="landing-pricing-currency">₹</span>
                <span className="landing-pricing-amount">14,999</span>
                <span className="landing-pricing-period">/month</span>
              </div>
              <p className="landing-pricing-desc">Ideal for medium projects up to 5,000 sq ft</p>
              <ul className="landing-pricing-features">
                <li className="included">Everything in Starter</li>
                <li className="included">Unlimited projects</li>
                <li className="included">Advanced AI predictions</li>
                <li className="included">Full resource optimization</li>
                <li className="included">Real-time tracking</li>
                <li className="included">Priority support</li>
              </ul>
              <button className="landing-btn landing-btn-primary landing-btn-full" onClick={() => setShowRegister(true)}>Start Free Trial</button>
            </div>
            
            <div className="landing-pricing-card">
              <span className="landing-pricing-name">Enterprise</span>
              <div className="landing-pricing-price">
                <span className="landing-pricing-amount">Custom</span>
              </div>
              <p className="landing-pricing-desc">For large commercial projects with complex requirements</p>
              <ul className="landing-pricing-features">
                <li className="included">Everything in Professional</li>
                <li className="included">Dedicated account manager</li>
                <li className="included">Custom integrations</li>
                <li className="included">On-site support</li>
                <li className="included">Training & onboarding</li>
                <li className="included">SLA guarantee</li>
              </ul>
              <button className="landing-btn landing-btn-outline landing-btn-full" onClick={() => setShowRegister(true)}>Contact Sales</button>
            </div>
          </div>
        </div>
      </section>

      {/* Testimonials */}
      <section className="landing-testimonials">
        <div className="landing-testimonials-container">
          <div className="landing-section-header">
            <span className="landing-section-badge">Testimonials</span>
            <h2 className="landing-section-title">Loved by Builders</h2>
          </div>
          
          <div className="landing-testimonials-grid">
            {testimonials.map((testimonial, i) => (
              <div key={i} className="landing-testimonial-card">
                <div className="landing-testimonial-rating">{testimonial.rating}</div>
                <p className="landing-testimonial-text">{testimonial.text}</p>
                <div className="landing-testimonial-author">
                  <div className="landing-author-avatar">{testimonial.initials}</div>
                  <div className="landing-author-info">
                    <span className="landing-author-name">{testimonial.name}</span>
                    <span className="landing-author-role">{testimonial.role}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="landing-cta">
        <div className="landing-cta-bg">
          <div className="landing-cta-glow"></div>
        </div>
        <div className="landing-cta-container">
          <div className="landing-cta-content">
            <h2>Ready to Build Smarter?</h2>
            <p>Join thousands of homeowners and contractors who've transformed their construction experience with BuildAI.</p>
            <div className="landing-cta-actions">
              <button className="landing-btn landing-btn-white landing-btn-lg" onClick={() => setShowRegister(true)}>
                Start Your Free Trial
              </button>
              <button className="landing-btn landing-btn-outline-white landing-btn-lg">
                Schedule a Demo
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="landing-footer" id="contact">
        <div className="landing-footer-container">
          <div className="landing-footer-grid">
            <div className="landing-footer-brand">
              <div className="landing-nav-logo">
                <div className="landing-logo-icon">🏗️</div>
                <span className="landing-logo-text">BuildAI</span>
              </div>
              <p className="landing-footer-desc">
                AI-powered construction planning platform for homeowners and contractors across India.
              </p>
              <div className="landing-social-links">
                <div className="landing-social-link">𝕏</div>
                <div className="landing-social-link">in</div>
                <div className="landing-social-link">📷</div>
              </div>
            </div>
            
            <div className="landing-footer-links">
              <h4>Product</h4>
              <a>Features</a>
              <a>How It Works</a>
              <a>Pricing</a>
              <a>API</a>
            </div>
            
            <div className="landing-footer-links">
              <h4>Company</h4>
              <a>About Us</a>
              <a>Careers</a>
              <a>Blog</a>
              <a>Press</a>
            </div>
            
            <div className="landing-footer-links">
              <h4>Support</h4>
              <a>Help Center</a>
              <a>Contact Us</a>
              <a>Privacy Policy</a>
              <a>Terms of Service</a>
            </div>
            
            <div className="landing-footer-contact">
              <h4>Get In Touch</h4>
              <p>📍 Mumbai, Maharashtra</p>
              <p>✉️ contact@buildai.in</p>
              <p>📞 +91 98765 43210</p>
            </div>
          </div>
          
          <div className="landing-footer-bottom">
            <p>© 2024 BuildAI. All rights reserved.</p>
            <p>Made with ❤️ in India</p>
          </div>
        </div>
      </footer>

      {/* Login Modal */}
      {showLogin && (
        <div className="landing-modal-overlay active" onClick={() => setShowLogin(false)}>
          <div className="landing-modal" onClick={(e) => e.stopPropagation()}>
            <button className="landing-modal-close" onClick={() => setShowLogin(false)}>✕</button>
            
            <div className="landing-modal-header">
              <h2>Welcome Back</h2>
              <p>Sign in to continue to BuildAI</p>
            </div>
            
            <form className="landing-auth-form" onSubmit={handleLogin}>
              <div className="landing-form-group">
                <label>Email Address</label>
                <input 
                  type="email" 
                  placeholder="you@example.com" 
                  value={loginForm.email}
                  onChange={(e) => setLoginForm({...loginForm, email: e.target.value})}
                  required 
                />
              </div>
              
              <div className="landing-form-group">
                <label>Password</label>
                <input 
                  type="password" 
                  placeholder="Enter your password" 
                  value={loginForm.password}
                  onChange={(e) => setLoginForm({...loginForm, password: e.target.value})}
                  required 
                />
              </div>
              
              <div className="landing-form-row">
                <label className="landing-checkbox-label">
                  <input type="checkbox" />
                  <span>Remember me</span>
                </label>
                <span className="landing-forgot-link">Forgot password?</span>
              </div>
              
              <button type="submit" className="landing-btn landing-btn-primary landing-btn-full">Sign In</button>
              
              <div className="landing-auth-divider">or continue with</div>
              
              <div className="landing-social-auth">
                <button type="button" className="landing-social-btn">G Google</button>
                <button type="button" className="landing-social-btn">⌘ GitHub</button>
              </div>
            </form>
            
            <p className="landing-auth-footer">
              Don't have an account? <a onClick={() => { setShowLogin(false); setShowRegister(true); }}>Sign up</a>
            </p>
          </div>
        </div>
      )}

      {/* Register Modal */}
      {showRegister && (
        <div className="landing-modal-overlay active" onClick={() => setShowRegister(false)}>
          <div className="landing-modal" onClick={(e) => e.stopPropagation()}>
            <button className="landing-modal-close" onClick={() => setShowRegister(false)}>✕</button>
            
            <div className="landing-modal-header">
              <h2>Create Account</h2>
              <p>Start your construction journey with BuildAI</p>
            </div>
            
            <form className="landing-auth-form" onSubmit={handleRegister}>
              <div className="landing-form-group">
                <label>Full Name</label>
                <input 
                  type="text" 
                  placeholder="Enter your full name" 
                  value={registerForm.full_name}
                  onChange={(e) => setRegisterForm({...registerForm, full_name: e.target.value})}
                  required 
                />
              </div>
              
              <div className="landing-form-group">
                <label>Email Address</label>
                <input 
                  type="email" 
                  placeholder="you@example.com" 
                  value={registerForm.email}
                  onChange={(e) => setRegisterForm({...registerForm, email: e.target.value})}
                  required 
                />
              </div>
              
              <div className="landing-form-group">
                <label>Phone Number</label>
                <input 
                  type="tel" 
                  placeholder="+91 98765 43210"
                  value={registerForm.phone}
                  onChange={(e) => setRegisterForm({...registerForm, phone: e.target.value})}
                />
              </div>
              
              <div className="landing-form-group">
                <label>I am a...</label>
                <div className="landing-role-selector">
                  <label className="landing-role-option">
                    <input 
                      type="radio" 
                      name="role" 
                      value="user" 
                      checked={registerForm.role === 'user'}
                      onChange={() => setRegisterForm({...registerForm, role: 'user'})}
                    />
                    <span className="landing-role-card">
                      <span className="landing-role-icon">🏠</span>
                      <span className="landing-role-name">Homeowner</span>
                    </span>
                  </label>
                  <label className="landing-role-option">
                    <input 
                      type="radio" 
                      name="role" 
                      value="contractor"
                      checked={registerForm.role === 'contractor'}
                      onChange={() => setRegisterForm({...registerForm, role: 'contractor'})}
                    />
                    <span className="landing-role-card">
                      <span className="landing-role-icon">👷</span>
                      <span className="landing-role-name">Contractor</span>
                    </span>
                  </label>
                </div>
              </div>
              
              <div className="landing-form-group">
                <label>Password</label>
                <input 
                  type="password" 
                  placeholder="Create a strong password"
                  value={registerForm.password}
                  onChange={(e) => setRegisterForm({...registerForm, password: e.target.value})}
                  required 
                />
              </div>
              
              <label className="landing-checkbox-label">
                <input type="checkbox" required />
                <span>I agree to the <a>Terms of Service</a> and <a>Privacy Policy</a></span>
              </label>
              
              <button type="submit" className="landing-btn landing-btn-primary landing-btn-full">Create Account</button>
            </form>
            
            <p className="landing-auth-footer">
              Already have an account? <a onClick={() => { setShowRegister(false); setShowLogin(true); }}>Sign in</a>
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
