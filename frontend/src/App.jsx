import React from "react";
import ChatWidget from "./ChatWidget";
import "./App.css";

function App() {
  return (
    <div className="App">
      {/* Demo Landing Page */}
      <div className="landing-page">
        <header className="header">
          <div className="logo">✨ Hair & Spa Luxury</div>
          <nav>
            <a href="#services">Services</a>
            <a href="#about">About</a>
            <a href="#contact">Contact</a>
          </nav>
        </header>

        <section className="hero">
          <div className="hero-content">
            <h1>Experience Premium Hair & Spa Services</h1>
            <p>
              Indulge in luxury treatments designed to rejuvenate your body and
              soul. Our expert stylists and therapists are here to pamper you.
            </p>
            <div className="cta-buttons">
              <button className="primary-btn">Book Now via Chat 💬</button>
              <button className="secondary-btn">View Services</button>
            </div>
          </div>
        </section>

        <section id="services" className="services">
          <h2>Our Services</h2>
          <div className="service-grid">
            <div className="service-card">
              <div className="service-icon">💇</div>
              <h3>Hair Services</h3>
              <p>Haircut, Coloring, Hair Spa & more</p>
            </div>
            <div className="service-card">
              <div className="service-icon">💆</div>
              <h3>Spa Treatments</h3>
              <p>Body Massage, Facial, Head Massage</p>
            </div>
            <div className="service-card">
              <div className="service-icon">💅</div>
              <h3>Nail Care</h3>
              <p>Manicure, Pedicure & Nail Art</p>
            </div>
            <div className="service-card">
              <div className="service-icon">👰</div>
              <h3>Bridal Services</h3>
              <p>Complete Bridal Makeover</p>
            </div>
          </div>
        </section>

        <section className="booking-info">
          <div className="info-card">
            <h2>📅 Easy Online Booking</h2>
            <p>
              Use our AI-powered chat assistant to book your appointment in
              seconds. Just click the chat button below and tell us what you
              need!
            </p>
            <ul>
              <li>✓ Instant availability check</li>
              <li>✓ Smart time slot suggestions</li>
              <li>✓ Easy rescheduling & cancellation</li>
              <li>✓ Confirmation via SMS/Email</li>
            </ul>
          </div>
        </section>

        <footer className="footer">
          <div className="footer-content">
            <div className="footer-section">
              <h4>Contact Us</h4>
              <p>📞 +91 98765 43210</p>
              <p>📧 info@hairspaluxury.com</p>
            </div>
            <div className="footer-section">
              <h4>Hours</h4>
              <p>Monday - Sunday</p>
              <p>9:00 AM - 8:00 PM IST</p>
            </div>
            <div className="footer-section">
              <h4>Location</h4>
              <p>123 MG Road</p>
              <p>Bangalore, Karnataka</p>
            </div>
          </div>
          <div className="footer-bottom">
            <p>© 2026 Hair & Spa Luxury. All rights reserved.</p>
          </div>
        </footer>
      </div>

      {/* Chat Widget */}
      <ChatWidget />
    </div>
  );
}

export default App;