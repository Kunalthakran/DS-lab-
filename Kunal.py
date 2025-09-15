#!/usr/bin/env python
# coding: utf-8

# In[3]:


class WeatherRecord:
    def __init__(self, date, city, temperature):
        self.date = date
        self.city = city
        self.temperature = temperature

    def __str__(self):
        return f"Date: {self.date}, City: {self.city}, Temp: {self.temperature}°C"


class WeatherDataStorage:
    def __init__(self, years, cities):
        self.years = years
        self.cities = cities
        self.data = [[None for _ in range(len(cities))] for _ in range(len(years))]

    def insert(self, year, city, temperature):
        if year in self.years and city in self.cities:
            row = self.years.index(year)
            col = self.cities.index(city)
            self.data[row][col] = temperature
        else:
            print("Invalid year or city!")

    def delete(self, year, city):
        if year in self.years and city in self.cities:
            row = self.years.index(year)
            col = self.cities.index(city)
            self.data[row][col] = None
        else:
            print("Invalid year or city!")

    def retrieve(self, city, year):
        if year in self.years and city in self.cities:
            row = self.years.index(year)
            col = self.cities.index(city)
            return self.data[row][col]
        return None

    def row_major_access(self):
        result = []
        for row in self.data:
            for val in row:
                result.append(val)
        return result

    def column_major_access(self):
        result = []
        for col in range(len(self.cities)):
            for row in range(len(self.years)):
                result.append(self.data[row][col])
        return result

    def handle_sparse_data(self):
        sparse_matrix = {}
        for i in range(len(self.years)):
            for j in range(len(self.cities)):
                if self.data[i][j] is not None:
                    sparse_matrix[(self.years[i], self.cities[j])] = self.data[i][j]
        return sparse_matrix

    def analyze_complexity(self):
        return {
            "Insert": "O(1)",
            "Delete": "O(1)",
            "Retrieve": "O(1)",
            "Row-major traversal": "O(n*m)",
            "Column-major traversal": "O(n*m)",
            "Sparse conversion": "O(n*m)"
        }


# Example Usage
years = [2023, 2024, 2025]
cities = ["Delhi", "Mumbai", "Chennai"]

storage = WeatherDataStorage(years, cities)
storage.insert(2023, "Delhi", 32.5)
storage.insert(2024, "Mumbai", 29.0)
storage.insert(2025, "Chennai", 35.2)

print("Retrieve Delhi 2023:", storage.retrieve("Delhi", 2023))
print("Row Major:", storage.row_major_access())
print("Column Major:", storage.column_major_access())
print("Sparse Representation:", storage.handle_sparse_data())
print("Complexity Analysis:", storage.analyze_complexity())


# In[ ]:





# In[ ]:




