import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Home from './components/Home';
import Marketing from './components/Marketing';
import Loyalty from './components/Loyalty';
import Personalization from './components/Personalization';
import Concierge from './components/Concierge';

function App() {
  return (
    <div className="App">
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/marketing" element={<Marketing />} />
        <Route path="/loyalty" element={<Loyalty />} />
        <Route path="/personalization" element={<Personalization />} />
        <Route path="/concierge" element={<Concierge />} />
      </Routes>
    </div>
  );
}

export default App;
