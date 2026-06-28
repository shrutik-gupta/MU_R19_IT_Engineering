# import matplotlib.pyplot as plt

# # Data for profits
# years = ["2021", "2024"]
# profits = [5.5, 10]  # Profits in billions

# # Create a bar chart for profits
# plt.figure(figsize=(6, 5))
# plt.bar(years, profits, color='gold')
# plt.xlabel("Year")
# plt.ylabel("Profits (in Billions)")
# plt.title("Growth of Profits from Same-Day Delivery (2021-2024)")
# plt.xticks(rotation=0)  # Rotate x-axis labels for better readability

# # Data for Prime member orders using same-day delivery
# prime_order_percentages = [70, 30]  # 70% using same-day delivery
# order_labels = ["Same-Day", "Other Delivery"]

# # Create a pie chart for Prime member orders
# plt.figure(figsize=(6, 6))
# plt.pie(prime_order_percentages, labels=order_labels, autopct="%1.1f%%", startangle=140)
# plt.title("Distribution of Prime Member Orders (2024)")

# # Data for order cut-off times and delivery success rates
# cut_off_times = ["Before 1 PM", "After 1 PM"]
# delivery_success_rates = [95, 70]  # Success rates in percentages

# # Create a bar chart for order cut-off times and delivery success rates
# plt.figure(figsize=(8, 6))
# bar_width = 0.35
# index = range(len(cut_off_times))
# plt.bar(index, delivery_success_rates, bar_width, label='Delivery Success Rate')
# # plt.bar([i + bar_width for i in index], prime_order_percentages, bar_width, label='Order Percentage')
# plt.xlabel("Order Cut-Off Time")
# plt.ylabel("Percentage")
# plt.title("Order Cut-Off Time vs. Delivery Success Rate & Order Percentage (2024)")
# plt.xticks([i + bar_width / 2 for i in index], cut_off_times, rotation=0)
# plt.legend()

# # Display all charts
# plt.tight_layout()
# plt.show()
import matplotlib.pyplot as plt

# Data for Prime Day and Average Daily Revenue comparison
years = [2018, 2019, 2020, 2021, 2022, 2023]
prime_day_revenue = [4.19, 7.16, 10.4, 11.2, 12.0, 12.9]
avg_daily_revenue = [1.41, 1.41, 1.41, 1.41, 1.41, 1.57]

# Plotting the data with a less wide figure size
plt.figure(figsize=(8, 6))

plt.plot(years, prime_day_revenue, label='Prime Day Revenue', marker='o', color='blue', linestyle='--')
plt.plot(years, avg_daily_revenue, label='Average Daily Revenue', marker='o', color='green', linestyle='--')

plt.fill_between(years, avg_daily_revenue, prime_day_revenue, color='lightblue', alpha=0.3)

plt.title('Prime Day Revenue vs Average Daily Revenue (2018-2023)', fontsize=14)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Revenue ($ Billion)', fontsize=12)
plt.legend()
plt.grid(True)


# Show the plot
plt.show()

