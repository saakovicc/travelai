import "./Hero.css";

function Hero(){

    return(

        <section className="hero">

            <div className="overlay"/>

            <div className="container-custom hero-content">

                <h1>

                    Your AI Travel Assistant

                </h1>

                <p>

                    Plan your perfect trip in minutes.

                </p>

                <div className="hero-search">

                    <input

                        placeholder="Where do you want to go?"

                    />

                    <button>

                        Search

                    </button>

                </div>

            </div>

        </section>

    )

}

export default Hero;