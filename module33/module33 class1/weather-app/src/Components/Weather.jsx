import React from "react";
import search_icon from "../assets/search.png";
import "./Weather.css";
import weather_icon from "../assets/cloud.png";
import humidity_icon from "../assets/humidity.png";
import wind_icon from "../assets/wind.png";
import { useRef, useState, useEffect } from "react";

function Weather() {
  const inputRef = useRef(null);

  const [weatherData, setWeatherData] = useState(false);
  const getweatherData = async (city) => {
    console.log(city);
    console.log("KEY:", import.meta.env.VITE_APP_ID);

    if (city === "") {
      setWeatherData(false);
      alert("Please enter a city name");
      return;
    }
    const url = `https://api.weatherapi.com/v1/current.json?key=${import.meta.env.VITE_APP_ID}&q=${city}`;

    try {
      const response = await fetch(url);
      const data = await response.json();
      console.log(data);
      setWeatherData({
        humidity: data.current.humidity,
        wind: data.current.wind_kph,
        location: data.location.name,
        country: data.location.country,
        condition: data.current.condition.text,
        temperature: data.current.temp_c,
        feels_like: data.current.feelslike_c,
        icon: `https:${data.current.condition.icon}`,
      });
    } catch (error) {
      console.error("Error fetching weather data:", error);
      setWeatherData(false);
    }
  };
  useEffect(() => {
    getweatherData("Dhaka");
  }, []);
  return (
    <div className="weather">
      <div className="search_bar">
        <input ref={inputRef} type="text" placeholder="Enter city name" />
        <img
          src={search_icon}
          alt="search"
          onClick={() => getweatherData(inputRef.current.value)}
        />
      </div>
      {weatherData ? (
        <>
          <img
            src={weatherData.icon}
            alt="weather icon"
            className="weather-icon"
          />
          <p className="tempareture">{weatherData.temperature}°C</p>
          <p className="location">
            {weatherData.location}, {weatherData.country}
          </p>
          <p className="condition">{weatherData.condition}</p>
          <p className="feels-like">Feels like {weatherData.feels_like}°C</p>
          <div className="weather-data">
            <div className="column">
              <img src={humidity_icon} alt="humidity icon" />
              <div>
                <p>{weatherData.humidity}%</p>
                <p>
                  <span>Humidity</span>
                </p>
              </div>
            </div>
            <div className="column">
              <img src={wind_icon} alt="wind icon" />
              <div>
                <p>{weatherData.wind} km/h</p>
                <p>
                  <span>Wind speed</span>
                </p>
              </div>
            </div>
          </div>
        </>
      ) : (
        <p> Loading....</p>
      )}
    </div>
  );
}

export default Weather;
