import React from 'react';

function SessionTable() {
  return (
    <div className="session-table">
      <h2>Session Table</h2>
      <table>
        <thead>
          <tr>
            <th>Session</th>
            <th>Speaker</th>
            <th>Time</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>React Basics</td>
            <td>John Doe</td>
            <td>10:00 AM</td>
          </tr>
          <tr>
            <td>Advanced React</td>
            <td>Jane Smith</td>
            <td>11:00 AM</td>
          </tr>
        </tbody>
      </table>
    </div>
  );
}

export default SessionTable;