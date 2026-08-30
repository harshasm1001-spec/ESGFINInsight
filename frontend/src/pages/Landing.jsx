import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { 
  Leaf, 
  BarChart3, 
  CheckCircle2, 
  ArrowRight, 
  TrendingUp, 
  ShieldCheck, 
  FileSearch, 
  Cpu, 
  Layers, 
  Globe2, 
  ChevronRight,
  Menu,
  X
} from 'lucide-react';

export default function Landing() {
  const [scrolled, setScrolled] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 50);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <div className="min-h-screen bg-slate-950 text-slate-200 font-sans selection:bg-emerald-500/30">
      
      {/* Dynamic Background Elements */}
      <div className="fixed inset-0 z-0 overflow-hidden pointer-events-none">
        <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] rounded-full bg-emerald-900/20 blur-[120px]" />
        <div className="absolute bottom-[-10%] right-[-10%] w-[50%] h-[50%] rounded-full bg-emerald-800/10 blur-[150px]" />
      </div>

      {/* Header */}
      <header className={`fixed top-0 w-full z-50 transition-all duration-300 ${scrolled ? 'bg-slate-950/80 backdrop-blur-md border-b border-white/5 py-4' : 'bg-transparent py-6'}`}>
        <div className="max-w-7xl mx-auto px-6 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-400 to-emerald-600 flex items-center justify-center shadow-lg shadow-emerald-500/20">
              <Leaf className="w-6 h-6 text-white" />
            </div>
            <span className="text-2xl font-bold tracking-tight text-white">ESGFIN<span className="text-emerald-400 font-light">Insight</span></span>
          </div>
          
          {/* Desktop Nav */}
          <nav className="hidden md:flex items-center gap-8 text-sm font-medium">
            <a href="#about" className="text-slate-300 hover:text-white transition-colors">About</a>
            <a href="#workflow" className="text-slate-300 hover:text-white transition-colors">Workflow</a>
            <a href="#features" className="text-slate-300 hover:text-white transition-colors">Features</a>
            
            <div className="h-6 w-px bg-white/10 mx-2"></div>
            
            <Link to="/public-register" className="text-slate-300 hover:text-white transition-colors">
              Sign Up as Viewer
            </Link>
            <Link to="/login" className="text-slate-300 hover:text-emerald-400 transition-colors flex items-center gap-2">
              Sign In
            </Link>
            <Link to="/register" className="bg-white text-emerald-950 hover:bg-emerald-50 px-5 py-2.5 rounded-full font-semibold transition-all hover:shadow-[0_0_20px_rgba(16,185,129,0.3)] hover:-translate-y-0.5">
              Register Company
            </Link>
          </nav>

          {/* Mobile Menu Toggle */}
          <button className="md:hidden text-slate-300" onClick={() => setMobileMenuOpen(!mobileMenuOpen)}>
            {mobileMenuOpen ? <X /> : <Menu />}
          </button>
        </div>

        {/* Mobile Nav */}
        {mobileMenuOpen && (
          <div className="md:hidden absolute top-full left-0 w-full bg-slate-900 border-b border-white/10 p-6 flex flex-col gap-4 shadow-2xl">
            <a href="#about" onClick={() => setMobileMenuOpen(false)} className="text-lg font-medium">About</a>
            <a href="#workflow" onClick={() => setMobileMenuOpen(false)} className="text-lg font-medium">Workflow</a>
            <a href="#features" onClick={() => setMobileMenuOpen(false)} className="text-lg font-medium">Features</a>
            <hr className="border-white/10 my-2" />
            <Link to="/public-register" onClick={() => setMobileMenuOpen(false)} className="text-lg font-medium text-emerald-400">Sign Up as Viewer</Link>
            <Link to="/login" onClick={() => setMobileMenuOpen(false)} className="text-lg font-medium text-white">Sign In</Link>
            <Link to="/register" onClick={() => setMobileMenuOpen(false)} className="bg-emerald-600 text-center py-3 rounded-xl font-bold text-white mt-2">Register Company</Link>
          </div>
        )}
      </header>

      <main className="relative z-10 pt-32">
        {/* Hero Section */}
        <section className="max-w-7xl mx-auto px-6 pt-16 pb-32">
          <div className="grid lg:grid-cols-2 gap-16 items-center">
            <div className="max-w-2xl">
              <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-sm font-semibold tracking-wide mb-8">
                <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
                AI-Powered ESG + Financial Intelligence
              </div>
              <h1 className="text-5xl lg:text-7xl font-extrabold text-white leading-[1.1] mb-8 tracking-tight">
                Transform your <br />
                <span className="text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 to-cyan-400">
                  Sustainability
                </span> & <br />
                Financial Health
              </h1>
              <p className="text-slate-400 text-lg md:text-xl mb-10 leading-relaxed font-light">
                ESGFIN Insight empowers manufacturing companies to seamlessly integrate ESG readiness with robust financial compliance. Benchmark performance, uncover gaps, and drive sustainable growth.
              </p>
              
              <div className="flex flex-col sm:flex-row items-center gap-4">
                <Link to="/register" className="w-full sm:w-auto bg-gradient-to-r from-emerald-500 to-emerald-600 hover:from-emerald-400 hover:to-emerald-500 text-white px-8 py-4 rounded-xl font-bold transition-all shadow-[0_0_30px_rgba(16,185,129,0.3)] hover:shadow-[0_0_40px_rgba(16,185,129,0.5)] hover:-translate-y-1 flex items-center justify-center gap-2 group">
                  Start Your Assessment 
                  <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
                </Link>
                <a href="#workflow" className="w-full sm:w-auto px-8 py-4 rounded-xl font-semibold text-slate-300 hover:text-white bg-white/5 hover:bg-white/10 border border-white/5 transition-all text-center">
                  How it works
                </a>
              </div>
              
              <div className="mt-12 flex items-center gap-6 text-sm text-slate-500 font-medium">
                <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /> Automated BRSR</div>
                <div className="flex items-center gap-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /> Deep Financials</div>
              </div>
            </div>
            
            {/* Hero Visual Mockup */}
            <div className="relative lg:ml-auto w-full max-w-lg perspective-1000">
              <div className="absolute inset-0 bg-gradient-to-tr from-emerald-500/20 to-cyan-500/20 blur-3xl rounded-full"></div>
              
              <div className="bg-slate-900/80 backdrop-blur-xl border border-white/10 rounded-3xl p-8 shadow-2xl relative z-10 transform rotate-y-[-5deg] rotate-x-[5deg] hover:rotate-0 transition-transform duration-700">
                <div className="flex justify-between items-start mb-8 pb-8 border-b border-white/10">
                  <div>
                    <p className="text-sm font-semibold text-slate-400 uppercase tracking-widest mb-2">Integrated Score</p>
                    <h2 className="text-7xl font-black text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 to-emerald-200">86.5</h2>
                  </div>
                  <div className="w-16 h-16 rounded-2xl bg-emerald-500/20 flex items-center justify-center">
                    <TrendingUp className="w-8 h-8 text-emerald-400" />
                  </div>
                </div>
                
                <div className="space-y-6">
                  <div>
                    <div className="flex justify-between text-sm font-medium mb-2">
                      <span className="text-slate-300">ESG Readiness</span>
                      <span className="text-emerald-400">90%</span>
                    </div>
                    <div className="h-2 w-full bg-slate-800 rounded-full overflow-hidden">
                      <div className="h-full bg-gradient-to-r from-emerald-600 to-emerald-400 w-[90%] rounded-full"></div>
                    </div>
                  </div>
                  
                  <div>
                    <div className="flex justify-between text-sm font-medium mb-2">
                      <span className="text-slate-300">Financial Compliance</span>
                      <span className="text-emerald-400">83%</span>
                    </div>
                    <div className="h-2 w-full bg-slate-800 rounded-full overflow-hidden">
                      <div className="h-full bg-gradient-to-r from-emerald-600 to-emerald-400 w-[83%] rounded-full"></div>
                    </div>
                  </div>
                </div>
                
                <div className="mt-8 bg-emerald-500/10 border border-emerald-500/20 rounded-xl p-4 flex items-start gap-3">
                  <ShieldCheck className="w-5 h-5 text-emerald-400 shrink-0 mt-0.5" />
                  <div>
                    <h4 className="text-emerald-400 font-bold text-sm">Performance: Very Good</h4>
                    <p className="text-xs text-slate-400 mt-1">Company is demonstrating strong alignment with global sustainability frameworks and healthy financial margins.</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Stats Section */}
        <section className="border-y border-white/5 bg-white/[0.02]">
          <div className="max-w-7xl mx-auto px-6 py-12 grid grid-cols-2 md:grid-cols-4 gap-8 divide-x divide-white/5">
            <div className="text-center">
              <h3 className="text-4xl font-black text-white mb-2">50+</h3>
              <p className="text-sm font-medium text-slate-400 uppercase tracking-wider">Companies Assessed</p>
            </div>
            <div className="text-center">
              <h3 className="text-4xl font-black text-white mb-2">17</h3>
              <p className="text-sm font-medium text-slate-400 uppercase tracking-wider">ESG Indicators</p>
            </div>
            <div className="text-center">
              <h3 className="text-4xl font-black text-white mb-2">6</h3>
              <p className="text-sm font-medium text-slate-400 uppercase tracking-wider">Financial Ratios</p>
            </div>
            <div className="text-center">
              <h3 className="text-4xl font-black text-emerald-400 mb-2">100%</h3>
              <p className="text-sm font-medium text-slate-400 uppercase tracking-wider">Audit Traceability</p>
            </div>
          </div>
        </section>

        {/* About Section */}
        <section id="about" className="max-w-7xl mx-auto px-6 py-32">
          <div className="text-center max-w-3xl mx-auto mb-16">
            <h2 className="text-3xl md:text-5xl font-bold text-white mb-6">Our Mission</h2>
            <p className="text-xl text-slate-400 leading-relaxed font-light">
              Manufacturing is evolving. We bridge the gap between environmental responsibility and financial viability by providing a unified, AI-driven assessment framework tailored for the modern enterprise.
            </p>
          </div>
          
          <div className="grid md:grid-cols-3 gap-8">
            <div className="bg-slate-900/50 border border-white/5 p-8 rounded-3xl hover:bg-slate-900 transition-colors">
              <div className="w-12 h-12 bg-blue-500/20 text-blue-400 rounded-2xl flex items-center justify-center mb-6">
                <Globe2 className="w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold text-white mb-3">Holistic Vision</h3>
              <p className="text-slate-400 leading-relaxed text-sm">
                Evaluating Environmental, Social, and Governance metrics (BRSR) comprehensively, ensuring your operations meet global sustainability goals without compromising on quality.
              </p>
            </div>
            
            <div className="bg-slate-900/50 border border-white/5 p-8 rounded-3xl hover:bg-slate-900 transition-colors">
              <div className="w-12 h-12 bg-amber-500/20 text-amber-400 rounded-2xl flex items-center justify-center mb-6">
                <BarChart3 className="w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold text-white mb-3">Financial Rigor</h3>
              <p className="text-slate-400 leading-relaxed text-sm">
                We dive deep into Balance Sheets and Income Statements, analyzing crucial ratios like ROA, Net Profit Margin, and Debt-to-Equity to guarantee fiscal health.
              </p>
            </div>
            
            <div className="bg-slate-900/50 border border-white/5 p-8 rounded-3xl hover:bg-slate-900 transition-colors">
              <div className="w-12 h-12 bg-emerald-500/20 text-emerald-400 rounded-2xl flex items-center justify-center mb-6">
                <Layers className="w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold text-white mb-3">Integrated Scoring</h3>
              <p className="text-slate-400 leading-relaxed text-sm">
                The proprietary ESGFIN Insight algorithm merges qualitative ESG data with quantitative financial health, delivering a single, unified performance rank.
              </p>
            </div>
          </div>
        </section>

        {/* Workflow Section */}
        <section id="workflow" className="relative py-32 bg-slate-900/30 border-y border-white/5">
          <div className="max-w-7xl mx-auto px-6">
            <div className="text-center mb-20">
              <h2 className="text-3xl md:text-5xl font-bold text-white mb-6">How It Works</h2>
              <p className="text-xl text-slate-400">A seamless 4-step process to generate actionable intelligence.</p>
            </div>
            
            <div className="grid md:grid-cols-4 gap-8 relative">
              {/* Connection line for desktop */}
              <div className="hidden md:block absolute top-12 left-24 right-24 h-0.5 bg-gradient-to-r from-emerald-500/0 via-emerald-500/20 to-emerald-500/0 z-0"></div>
              
              {[
                { step: "01", title: "Upload Data", icon: <FileSearch />, desc: "Securely upload your BRSR reports and financial statements (Excel/PDF)." },
                { step: "02", title: "AI Extraction", icon: <Cpu />, desc: "Our engine parses raw documents to extract 17 ESG indicators and financial data." },
                { step: "03", title: "Assessment", icon: <CheckCircle2 />, desc: "Automated calculation of compliance scores based on standardized formulas." },
                { step: "04", title: "ESGFIN Rank", icon: <TrendingUp />, desc: "Receive your integrated score, performance category, and actionable insights." }
              ].map((item, i) => (
                <div key={i} className="relative z-10 flex flex-col items-center text-center">
                  <div className="w-24 h-24 rounded-full bg-slate-950 border-4 border-slate-900 flex items-center justify-center mb-6 shadow-xl relative group">
                    <div className="absolute inset-0 rounded-full bg-emerald-500/20 blur-md opacity-0 group-hover:opacity-100 transition-opacity"></div>
                    <div className="text-emerald-400 w-10 h-10">{item.icon}</div>
                    <div className="absolute -top-3 -right-3 w-8 h-8 rounded-full bg-emerald-500 text-white font-bold flex items-center justify-center text-sm shadow-lg">
                      {item.step}
                    </div>
                  </div>
                  <h3 className="text-xl font-bold text-white mb-3">{item.title}</h3>
                  <p className="text-slate-400 text-sm leading-relaxed">{item.desc}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* Features / Details Section */}
        <section id="features" className="max-w-7xl mx-auto px-6 py-32">
          <h2 className="text-3xl md:text-5xl font-bold text-white mb-16 text-center">Comprehensive Assessment Model</h2>
          
          <div className="grid lg:grid-cols-2 gap-16 items-center mb-24">
            <div>
              <h3 className="text-2xl font-bold text-emerald-400 mb-4">Environmental, Social & Governance</h3>
              <p className="text-slate-400 text-lg mb-8 leading-relaxed">
                We extract key variables from your Business Responsibility and Sustainability Report (BRSR). Our qualitative engine maps disclosures against global standards to ensure your operations are socially responsible and environmentally sound.
              </p>
              <ul className="space-y-4">
                {[
                  "Environmental Impact & Emissions",
                  "Social Responsibility & Labor Practices",
                  "Corporate Governance & Ethics",
                  "Automated Disclosure Verification"
                ].map((li, i) => (
                  <li key={i} className="flex items-center gap-3 text-slate-300">
                    <div className="w-6 h-6 rounded-full bg-emerald-500/20 flex items-center justify-center text-emerald-400">
                      <CheckCircle2 className="w-4 h-4" />
                    </div>
                    {li}
                  </li>
                ))}
              </ul>
            </div>
            <div className="bg-slate-900 border border-white/10 rounded-3xl p-8 shadow-xl">
              <div className="space-y-4">
                {['Scope 1 Emissions', 'Energy Intensity', 'Board Independence', 'Gender Diversity'].map((metric, i) => (
                  <div key={i} className="bg-slate-950 rounded-xl p-4 flex justify-between items-center border border-white/5">
                    <span className="text-slate-300 font-medium">{metric}</span>
                    <span className="text-emerald-400 text-sm font-bold bg-emerald-500/10 px-2 py-1 rounded">Tracked</span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          <div className="grid lg:grid-cols-2 gap-16 items-center">
            <div className="order-2 lg:order-1 bg-slate-900 border border-white/10 rounded-3xl p-8 shadow-xl">
              <div className="space-y-4">
                {[
                  { name: "Current Ratio", score: "High" },
                  { name: "Net Profit Margin", score: "Stable" },
                  { name: "Return on Assets (ROA)", score: "Optimal" },
                  { name: "Debt-to-Equity", score: "Low Risk" },
                ].map((metric, i) => (
                  <div key={i} className="bg-slate-950 rounded-xl p-4 flex justify-between items-center border border-white/5">
                    <span className="text-slate-300 font-medium">{metric.name}</span>
                    <span className="text-cyan-400 text-sm font-bold bg-cyan-500/10 px-2 py-1 rounded">{metric.score}</span>
                  </div>
                ))}
              </div>
            </div>
            <div className="order-1 lg:order-2">
              <h3 className="text-2xl font-bold text-cyan-400 mb-4">Deep Financial Analytics</h3>
              <p className="text-slate-400 text-lg mb-8 leading-relaxed">
                Profitability and liquidity are paramount. ESGFIN Insight parses raw balance sheets and income statements to calculate critical financial ratios. We benchmark these scores to determine overall financial compliance.
              </p>
              <ul className="space-y-4">
                {[
                  "Liquidity & Solvency Tracking",
                  "Profitability Benchmarking",
                  "Asset Turnover Efficiency",
                  "Automated Score Calculation"
                ].map((li, i) => (
                  <li key={i} className="flex items-center gap-3 text-slate-300">
                    <div className="w-6 h-6 rounded-full bg-cyan-500/20 flex items-center justify-center text-cyan-400">
                      <CheckCircle2 className="w-4 h-4" />
                    </div>
                    {li}
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </section>

        {/* CTA Section */}
        <section className="border-t border-white/10 bg-gradient-to-b from-slate-950 to-emerald-950">
          <div className="max-w-4xl mx-auto px-6 py-32 text-center">
            <h2 className="text-4xl md:text-5xl font-black text-white mb-8">Ready to measure your true impact?</h2>
            <p className="text-xl text-slate-400 mb-12 font-light">
              Join leading manufacturing companies in tracking integrated sustainability and financial health.
            </p>
            <Link to="/register" className="inline-flex items-center gap-2 bg-white text-emerald-950 hover:bg-emerald-50 px-8 py-4 rounded-xl font-bold transition-all shadow-[0_0_30px_rgba(255,255,255,0.2)] hover:shadow-[0_0_40px_rgba(255,255,255,0.3)] hover:-translate-y-1">
              Create Company Account <ChevronRight className="w-5 h-5" />
            </Link>
          </div>
        </section>
      </main>

      {/* Footer */}
      <footer className="bg-slate-950 border-t border-white/5 py-12 text-sm text-slate-500">
        <div className="max-w-7xl mx-auto px-6 flex flex-col md:flex-row items-center justify-between gap-6">
          <div className="flex items-center gap-2 text-emerald-400/80">
            <Leaf className="w-5 h-5" />
            <span className="font-bold tracking-tight text-white">ESGFIN Insight</span>
          </div>
          <p>© {new Date().getFullYear()} ESGFIN Insight Platform. All rights reserved.</p>
          <div className="flex gap-6">
            <a href="#" className="hover:text-emerald-400 transition-colors">Privacy Policy</a>
            <a href="#" className="hover:text-emerald-400 transition-colors">Terms of Service</a>
          </div>
        </div>
      </footer>
    </div>
  );
}
