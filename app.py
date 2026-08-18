from rems.energy import (
    forecast_solar,
    grid_balance,
    calculate_emv,
    solar_efficiency,
    load_forecast,
    renewable_contribution,
    battery_simulation,
    co2_saved,
)

def main():
    print("=== Renewable Energy Management System ===")
    print("Solar forecast:", forecast_solar(850, 32), "kW")
    print("Grid balance:", grid_balance(450, 120, 80, 60, 200))
    print("EMV:", calculate_emv([(0.30, 200000), (0.20, 150000)]))
    print("Solar efficiency:", solar_efficiency(400, 320), "%")
    print("Next load forecast:", load_forecast([450, 460, 470, 455, 465]), "MW")
    print("Renewable contribution:", renewable_contribution(
        {"wind": 120, "solar": 80, "hydro": 60, "thermal": 200}
    ))
    print("Battery:", battery_simulation(50, 10, 30))
    print("CO2 saved:", co2_saved(50, 0.9), "tons")

if __name__ == "__main__":
    main()
