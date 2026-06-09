import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Background from './components/layout/Background';
import Header from './components/layout/Header';
import Footer from './components/layout/Footer';
import HomePage from './pages/HomePage';
import ChatPage from './pages/ChatPage';
import ComparePage from './pages/ComparePage';
import MatchesPage from './pages/MatchesPage';
import MatchDetailPage from './pages/MatchDetailPage';
import PlayerDetailPage from './pages/PlayerDetailPage';
import HistoryPage from './pages/HistoryPage';
import StandingsPage from './pages/StandingsPage';
import PredictionsPage from './pages/PredictionsPage';
import VenuesPage from './pages/VenuesPage';

export default function App() {
  return (
    <BrowserRouter>
      <div className="relative min-h-screen">
        <Background />
        <Header />
        <main className="relative z-10">
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/chat" element={<ChatPage />} />
            <Route path="/compare" element={<ComparePage />} />
            <Route path="/player/:name" element={<PlayerDetailPage />} />
            <Route path="/matches" element={<MatchesPage />} />
            <Route path="/match/:id" element={<MatchDetailPage />} />
            <Route path="/standings" element={<StandingsPage />} />
            <Route path="/predictions" element={<PredictionsPage />} />
            <Route path="/venues" element={<VenuesPage />} />
            <Route path="/history" element={<HistoryPage />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </BrowserRouter>
  );
}
