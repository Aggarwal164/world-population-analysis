-- 1. Get the most populated countries
SELECT country, population
FROM world_population
ORDER BY population DESC
LIMIT 10;

-- 2. Average population by region
SELECT region, AVG(population) as avg_population
FROM world_population
GROUP BY region
ORDER BY avg_population DESC;

-- 3. Countries with population above 100 Million
SELECT country_name
FROM world_population
WHERE population > 100000000;

-- 4. Growth rate analysis (Assuming growth_rate column exists)
SELECT country, population, growth_rate
FROM world_population
WHERE growth_rate > 2.0
ORDER BY growth_rate DESC;
