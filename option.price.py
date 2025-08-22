
# Black-Scholes Option Pricing Model
# This script calculates European call and put option prices.
# Written for my own learning and practice.

import math
from scipy.stats import norm


# Function to calculate option price
def black_scholes_price(S, K, T, r, sigma, option_type='call'):
	# S: stock price, K: strike price, T: time to expiry (years)
	# r: risk-free rate, sigma: volatility, option_type: 'call' or 'put'
	d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
	d2 = d1 - sigma * math.sqrt(T)
	if option_type == 'call':
		return S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)
	elif option_type == 'put':
		return K * math.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
	else:
		print("Invalid option type. Use 'call' or 'put'.")
		return None


if __name__ == "__main__":
	print("Black-Scholes Option Pricing Calculator")
	try:
		S = float(input("Stock price: "))
		K = float(input("Strike price: "))
		T = float(input("Time to expiry (years): "))
		r = float(input("Risk-free rate (as decimal): "))
		sigma = float(input("Volatility (as decimal): "))
		option_type = input("Option type ('call' or 'put'): ").strip().lower()
		result = black_scholes_price(S, K, T, r, sigma, option_type)
		if result is not None:
			print(f"\n{option_type.capitalize()} option price: {result:.4f}")
	except Exception as e:
		print("Something went wrong. Please check your inputs.")
