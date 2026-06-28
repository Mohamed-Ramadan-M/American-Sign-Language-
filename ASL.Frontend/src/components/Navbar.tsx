import { Link, useLocation } from 'react-router-dom';
import { useState, useRef, useEffect } from 'react';
import './Navbar.css';

const Navbar: React.FC = () => {
  const location = useLocation();
  const [isDropdownOpen, setIsDropdownOpen] = useState<boolean>(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  // Close dropdown when clicking outside
  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target as Node)) {
        setIsDropdownOpen(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, []);

  // Close dropdown when navigating to a new page
  useEffect(() => {
    setIsDropdownOpen(false);
  }, [location.pathname]);

  const toggleDropdown = (): void => {
    setIsDropdownOpen(!isDropdownOpen);
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLSpanElement>): void => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      toggleDropdown();
    }
  };

  return (
    <nav className="navbar">
      <div className="navbar-logo">
        <Link to="/">ASL Learning</Link>
      </div>
      <ul className="navbar-links">
        <li className={location.pathname === '/detection' ? 'active' : ''}>
          <Link to="/detection">Detection</Link>
        </li>
        <li className={location.pathname.includes('/exercises') ? 'active' : ''}>
          <Link to="/exercises">Exercises</Link>
        </li>
        <li className={location.pathname === '/dictionary' ? 'active' : ''}>
          <Link to="/dictionary">Dictionary</Link>
        </li>
        <li className={location.pathname.includes('/pvp') ? 'active' : ''}>
          <div className="dropdown" ref={dropdownRef}>
            <span 
              onClick={toggleDropdown}
              onKeyDown={handleKeyDown}
              tabIndex={0}
              role="button"
              aria-expanded={isDropdownOpen}
              aria-haspopup="true"
            >
              PvP {isDropdownOpen ? '▲' : '▼'}
            </span>
            <div className={`dropdown-content ${isDropdownOpen ? 'show' : ''}`}>
              <Link to="/pvp/create">Create Match</Link>
              <Link to="/pvp/join">Join Match</Link>
              <Link to="/pvp/active">Active Matches</Link>
              <Link to="/pvp/history">Match History</Link>
            </div>
          </div>
        </li>
      </ul>
    </nav>
  );
};

export default Navbar;