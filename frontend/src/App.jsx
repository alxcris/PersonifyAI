import { useState } from 'react'
import './App.css'

function App() {
  return (
    <div className="app_page">
      <div className="sidebar">
        <div className="sidebar_header">
          <h1 style={{color: '#ffffff', marginBottom: '20px'}}> PersonifyAI</h1>
        </div>

        <div className="sidebar_list">
          <p> Sasuke Uchiha</p>
          <p> Ayanokoji Kiyotaka</p>
          <p> Lelouch Lamperouge</p>
        </div>

        <button className="create_character">Create Character</button>
      </div>

      <div className="main_area">
        <div className="header">
          <div className="search_box">
            <input type="text" className="search_bar" placeholder="🔍 Search for a character..."></input>
          </div>
          <div className="user_profile">
            <span className="user_profile">👤 Username</span>
            <span className="auth_links">Login / Logout</span>
          </div>
        </div>

        <div className="characters_showcase">
          <h2 style={{marginBottom: '20px'}}> For You</h2>
          <div className="character_card">
            <div className="avatar">🤖</div>
            <div className="description">
              <h3>Sasuke Uchiha</h3>
              <p>The Uchiha clan member that seeks revenge on the person that destroyed his clan. A brilliant Shinobi with Mangekyo Sharingan</p>
            </div>
          </div>
          <div className="character_card">
            <div className="avatar">🤖</div>
            <div className="description">
              <h3>Ayanokoji Kiyotaka</h3>
              <p>The Whiteroom genius that tries to fight his way up in the Advanced Nurturing High School. He is a cold and detached person and a really good strategist.</p>
            </div>
          </div>
          <div className="character_card">
            <div className="avatar">🤖</div>
            <div className="description">
              <h3>Lelouch Lamperouge</h3>
              <p>Being a victim of the Britania-Japan war,  Lelouch tries to overcome the hardships of war with his extraordinary mind and the magical eye Geass that commands people to do as he pleases.He cares about his friends but he can still be ruthless, doing anything to achieve his goals</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
