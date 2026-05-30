import { useState } from 'react';
import { LayoutDashboard, Database } from 'lucide-react';
import EnrichSection from './components/EnrichSection';
import ResultsSection from './components/ResultsSection';

function App() {
  const [activeTab, setActiveTab] = useState('enrich');

  return (
    <div className="min-h-screen flex flex-col bg-slate-50">
      {/* Header */}
      <header className="bg-white border-b border-slate-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-3">
              <div className="bg-brand-500 p-2 rounded-lg">
                <Database className="w-6 h-6 text-white" />
              </div>
              <h1 className="text-xl font-bold text-slate-900 tracking-tight">
                Prospect Research Agent
              </h1>
            </div>
            
            {/* Desktop Navigation */}
            <nav className="hidden sm:flex space-x-4">
              <button
                onClick={() => setActiveTab('enrich')}
                className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
                  activeTab === 'enrich' 
                    ? 'bg-brand-50 text-brand-600' 
                    : 'text-slate-600 hover:text-slate-900 hover:bg-slate-50'
                }`}
              >
                <div className="flex items-center space-x-2">
                  <LayoutDashboard className="w-4 h-4" />
                  <span>Enrich Company</span>
                </div>
              </button>
              <button
                onClick={() => setActiveTab('results')}
                className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
                  activeTab === 'results' 
                    ? 'bg-brand-50 text-brand-600' 
                    : 'text-slate-600 hover:text-slate-900 hover:bg-slate-50'
                }`}
              >
                <div className="flex items-center space-x-2">
                  <Database className="w-4 h-4" />
                  <span>Results Database</span>
                </div>
              </button>
            </nav>
          </div>
        </div>
      </header>

      {/* Mobile Navigation (bottom bar) */}
      <div className="sm:hidden fixed bottom-0 left-0 right-0 bg-white border-t border-slate-200 z-10">
        <div className="grid grid-cols-2">
          <button
            onClick={() => setActiveTab('enrich')}
            className={`flex flex-col items-center py-3 ${
              activeTab === 'enrich' ? 'text-brand-600' : 'text-slate-600'
            }`}
          >
            <LayoutDashboard className="w-5 h-5 mb-1" />
            <span className="text-xs font-medium">Enrich</span>
          </button>
          <button
            onClick={() => setActiveTab('results')}
            className={`flex flex-col items-center py-3 ${
              activeTab === 'results' ? 'text-brand-600' : 'text-slate-600'
            }`}
          >
            <Database className="w-5 h-5 mb-1" />
            <span className="text-xs font-medium">Results</span>
          </button>
        </div>
      </div>

      {/* Main Content */}
      <main className="flex-grow max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 w-full pb-24 sm:pb-8">
        {activeTab === 'enrich' ? <EnrichSection /> : <ResultsSection />}
      </main>
    </div>
  );
}

export default App;
