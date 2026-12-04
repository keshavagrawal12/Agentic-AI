# Learning Reflection

**Name:** Keshav Agrawal
**Registration Number:** 24215213

## 1. Why did you select this particular application?
I am interested in motorsport, so I wanted to work on data that I enjoy. Race results are also easy to understand, which let me focus on building the API properly.

## 2. How does your API address a data science problem?
A raw results table does not clearly show who is performing well. My API cleans and groups the data and gives useful figures such as points, average finish, consistency and standings. It also checks the quality of the data by finding missing values and unusual pit stop times.

## 3. What custom actions did you implement?
- Driver performance summary
- Head to head comparison of two drivers
- Driver and team standings
- Pit stop outlier detection using the IQR method
- Missing value report

## 4. What is the significance of the OpenAPI specification?
It is a standard description of the API. It lists every endpoint, its inputs and its responses. Another person or program can understand how to use the API without reading my code. FastAPI creates it automatically, and Swagger UI and ReDoc are built from it.

## 5. What challenges did you encounter, and how did you resolve them?
- **Empty values:** Pandas stores empty values as NaN, which cannot be sent in a JSON response. I converted them to null before returning the data.
- **Running the server in a notebook:** A normal server call keeps the cell busy. I started Uvicorn in a background thread so that I could test the API from the next cells.
- **Wrong entries:** A result could be added twice, or a retired driver could be given a finishing position. I added checks that return a clear error message.

## 6. What improvements would you make in the future?
- Save new results permanently in a database such as SQLite.
- Use a larger public dataset with real race results.
- Add charts for points progress across the season.
- Add update and delete endpoints.
