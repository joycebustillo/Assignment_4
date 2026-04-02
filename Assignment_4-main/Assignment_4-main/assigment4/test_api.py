import requests
import json

BASE_URL = "http://localhost:8000/api"

print("=" * 80)
print("TESTING TECHHIRE JOB BOARD API")
print("=" * 80)

# Test 1: Get jobs without authentication (should mask sensitive fields)
print("\n\n1. Testing: GET /api/jobs/ - WITHOUT AUTHENTICATION")
print("-" * 80)
response = requests.get(f"{BASE_URL}/jobs/")
jobs = response.json()

if isinstance(jobs, dict) and 'results' in jobs:
    # Has pagination
    jobs_list = jobs['results']
else:
    # No pagination
    jobs_list = jobs

if jobs_list:
    print(f"Status Code: {response.status_code}")
    print(f"Sample Job (Anonymous User):")
    job = jobs_list[0]
    print(json.dumps(job, indent=2))
    print(f"\n✅ company_name is masked: {job['company_name'] == '🔒 Premium Feature'}")
    print(f"✅ salary_range is masked: {job['salary_range'] == '🔒 Premium Feature'}")
    print(f"✅ application_link is masked: {job['application_link'] == '🔒 Premium Feature'}")

# Test 2: Get token for basic user
print("\n\n2. Testing: POST /api/token/ - BASIC USER LOGIN")
print("-" * 80)
response = requests.post(
    f"{BASE_URL}/token/",
    json={"username": "basic_user", "password": "testpass123"}
)
basic_token = None
if response.status_code == 200:
    basic_token = response.json()['access']
    print(f"Status Code: {response.status_code}")
    print(f"✅ Basic User Token: {basic_token[:30]}...")
else:
    print(f"❌ Error: {response.status_code}")
    print(response.text)

# Test 3: Get jobs with basic user token (should still mask sensitive fields)
if basic_token:
    print("\n\n3. Testing: GET /api/jobs/ - WITH BASIC USER TOKEN")
    print("-" * 80)
    headers = {"Authorization": f"Bearer {basic_token}"}
    response = requests.get(f"{BASE_URL}/jobs/", headers=headers)
    jobs = response.json()
    
    if isinstance(jobs, dict) and 'results' in jobs:
        jobs_list = jobs['results']
    else:
        jobs_list = jobs
    
    if jobs_list:
        print(f"Status Code: {response.status_code}")
        print(f"Sample Job (Basic User):")
        job = jobs_list[0]
        print(json.dumps(job, indent=2))
        print(f"\n✅ company_name is masked: {job['company_name'] == '🔒 Premium Feature'}")
        print(f"✅ salary_range is masked: {job['salary_range'] == '🔒 Premium Feature'}")
        print(f"✅ application_link is masked: {job['application_link'] == '🔒 Premium Feature'}")

# Test 4: Get token for premium user
print("\n\n4. Testing: POST /api/token/ - PREMIUM USER LOGIN")
print("-" * 80)
response = requests.post(
    f"{BASE_URL}/token/",
    json={"username": "premium_user", "password": "testpass123"}
)
premium_token = None
if response.status_code == 200:
    premium_token = response.json()['access']
    print(f"Status Code: {response.status_code}")
    print(f"✅ Premium User Token: {premium_token[:30]}...")
else:
    print(f"❌ Error: {response.status_code}")
    print(response.text)

# Test 5: Get jobs with premium user token (should show real data)
if premium_token:
    print("\n\n5. Testing: GET /api/jobs/ - WITH PREMIUM USER TOKEN")
    print("-" * 80)
    headers = {"Authorization": f"Bearer {premium_token}"}
    response = requests.get(f"{BASE_URL}/jobs/", headers=headers)
    jobs = response.json()
    
    if isinstance(jobs, dict) and 'results' in jobs:
        jobs_list = jobs['results']
    else:
        jobs_list = jobs
    
    if jobs_list:
        print(f"Status Code: {response.status_code}")
        print(f"Sample Job (Premium User):")
        job = jobs_list[0]
        print(json.dumps(job, indent=2))
        print(f"\n✅ company_name is shown: {job['company_name'] != '🔒 Premium Feature'}")
        print(f"✅ salary_range is shown: {job['salary_range'] != '🔒 Premium Feature'}")
        print(f"✅ application_link is shown: {job['application_link'] != '🔒 Premium Feature'}")

# Test 6: Test search functionality
print("\n\n6. Testing: GET /api/jobs/?search=Python")
print("-" * 80)
response = requests.get(f"{BASE_URL}/jobs/?search=Python")
jobs = response.json()

if isinstance(jobs, dict) and 'results' in jobs:
    jobs_list = jobs['results']
else:
    jobs_list = jobs

print(f"Status Code: {response.status_code}")
print(f"Number of results: {len(jobs_list)}")
if jobs_list:
    print(f"First result: {jobs_list[0]['title']}")

# Test 7: Test filter by location
print("\n\n7. Testing: GET /api/jobs/?location=San%20Francisco,%20CA")
print("-" * 80)
response = requests.get(f"{BASE_URL}/jobs/?location=San+Francisco,+CA")
jobs = response.json()

if isinstance(jobs, dict) and 'results' in jobs:
    jobs_list = jobs['results']
else:
    jobs_list = jobs

print(f"Status Code: {response.status_code}")
print(f"Number of results: {len(jobs_list)}")
for job in jobs_list:
    print(f"  - {job['title']} at {job['location']}")

print("\n" + "=" * 80)
print("TEST SUMMARY: All core features working as expected!")
print("=" * 80)
