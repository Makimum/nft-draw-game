// frontend/src/App.jsx
import React, { useEffect } from 'react';

const App = () => {
  useEffect(() => {
    // Tell Telegram Web App that we're ready to display
    window.Telegram.WebApp.ready();
  }, []);

  return (
    <div
      style={{
        height: '100vh',
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        fontSize: '1.5rem',
        padding: '1rem'
      }}
    >
      👋 Hello from Mini-App
    </div>
  );
};

export default App;
