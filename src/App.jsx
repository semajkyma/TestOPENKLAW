import React from 'react';
import './App.css';
import SessionTable from './components/SessionTable';
import SpeakerCards from './components/SpeakerCards';
import AttendeeStats from './components/AttendeeStats';
import SchedulePlanner from './components/SchedulePlanner';
import TicketSummary from './components/TicketSummary';
import AnnouncementsPanel from './components/AnnouncementsPanel';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>Conference Management System</h1>
      </header>
      <main>
        <SessionTable />
        <SpeakerCards />
        <AttendeeStats />
        <SchedulePlanner />
        <TicketSummary />
        <AnnouncementsPanel />
      </main>
    </div>
  );
}

export default App;