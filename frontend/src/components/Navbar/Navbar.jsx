import "./Navbar.css";

import { Link } from "react-router-dom";

function Navbar(){

    return(

        <nav className="navbar">

            <div className="container-custom navbar-content">

                <Link to="/" className="logo">

                    Travel<span>AI</span>

                </Link>

                <div className="nav-links">

                    <a href="#">How it works</a>

                    <a href="#">Destinations</a>

                    <a href="#">About</a>

                </div>

                <div className="nav-buttons">

                    <Link to="/login">

                        <button className="login-btn">

                            Login

                        </button>

                    </Link>

                    <Link to="/register">

                        <button className="signup-btn">

                            Sign Up

                        </button>

                    </Link>

                </div>

            </div>

        </nav>

    )

}

export default Navbar;