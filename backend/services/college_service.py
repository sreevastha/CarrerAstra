"""
College Service
Handles all college-related data and queries
"""

import logging
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)


class CollegeService:
    """Service class for college data management"""
    
    def __init__(self):
        """Initialize college service with mock data"""
        self.colleges = self._load_college_data()
        logger.info(f"College service initialized with {len(self.colleges)} colleges")
    
    def _load_college_data(self) -> List[Dict[str, Any]]:
        """Load college data (in production, this would come from a database)"""
        return [
            {
                'id': '1',
                'name': 'Govt. Gandhi Memorial Science College',
                'district': 'Jammu',
                'type': 'Government',
                'courses': ['B.Sc. Medical', 'B.Sc. Non-Medical', 'BCA', 'M.Sc.', 'B.Sc. Statistics'],
                'rating': 4.5,
                'facilities': ['Library', 'Labs', 'Hostel', 'Sports Complex', 'Wi-Fi'],
                'website': 'http://www.ggmsciencecollege.in/',
                'established': 1945,
                'affiliation': 'University of Jammu'
            },
            {
                'id': '2',
                'name': 'Govt. College for Women, Parade Ground',
                'district': 'Jammu',
                'type': 'Government',
                'courses': ['B.A.', 'B.Sc.', 'B.Com', 'Home Science', 'BCA'],
                'rating': 4.3,
                'facilities': ['Wi-Fi', 'Auditorium', 'Girls Hostel', 'Library', 'Smart Classrooms'],
                'established': 1955,
                'affiliation': 'University of Jammu'
            },
            {
                'id': '3',
                'name': 'Amar Singh College',
                'district': 'Srinagar',
                'type': 'Government',
                'courses': ['B.A.', 'B.Sc.', 'B.Com', 'Mass Communication', 'BCA'],
                'rating': 4.4,
                'facilities': ['Heritage Building', 'Smart Classrooms', 'Library', 'Computer Lab'],
                'website': 'http://www.amarsinghcollege.org/',
                'established': 1909,
                'affiliation': 'University of Kashmir'
            },
            {
                'id': '4',
                'name': 'Govt. Degree College, Baramulla',
                'district': 'Baramulla',
                'type': 'Government',
                'courses': ['B.A.', 'B.Sc.', 'BCA', 'BBA', 'Mass Media', 'B.Com'],
                'rating': 4.2,
                'facilities': ['Hostel', 'Computer Lab', 'Gym', 'Library', 'Playground'],
                'established': 1955,
                'affiliation': 'University of Kashmir'
            },
            {
                'id': '5',
                'name': 'Govt. Degree College, Kathua',
                'district': 'Kathua',
                'type': 'Government',
                'courses': ['B.Sc.', 'B.A.', 'B.Com', 'BBA', 'BCA'],
                'rating': 4.0,
                'facilities': ['Playground', 'Library', 'Computer Lab', 'Cafeteria'],
                'established': 1972,
                'affiliation': 'University of Jammu'
            },
            {
                'id': '6',
                'name': 'Govt. College of Engineering & Technology',
                'district': 'Jammu',
                'type': 'Government',
                'courses': ['B.Tech CSE', 'B.Tech Mechanical', 'B.Tech Civil', 'B.Tech Electrical'],
                'rating': 4.6,
                'facilities': ['Hostels', 'Advanced Labs', 'Library', 'Wi-Fi', 'Sports Complex', 'Placement Cell'],
                'website': 'http://www.gcetjammu.ac.in/',
                'established': 1966,
                'affiliation': 'University of Jammu'
            },
            {
                'id': '7',
                'name': 'Govt. Medical College Jammu',
                'district': 'Jammu',
                'type': 'Government',
                'courses': ['MBBS', 'MD', 'MS', 'B.Sc. Nursing'],
                'rating': 4.7,
                'facilities': ['Hospital', 'Advanced Labs', 'Library', 'Hostel', 'Research Centers'],
                'website': 'http://www.gmcjammu.nic.in/',
                'established': 1973,
                'affiliation': 'University of Jammu'
            },
            {
                'id': '8',
                'name': 'Govt. Degree College for Women, Anantnag',
                'district': 'Anantnag',
                'type': 'Government',
                'courses': ['B.A.', 'B.Sc.', 'B.Com', 'BCA', 'Home Science'],
                'rating': 4.1,
                'facilities': ['Girls Hostel', 'Library', 'Computer Lab', 'Sports Facilities'],
                'established': 1995,
                'affiliation': 'University of Kashmir'
            },
            {
                'id': '9',
                'name': 'Govt. Degree College, Poonch',
                'district': 'Poonch',
                'type': 'Government',
                'courses': ['B.A.', 'B.Sc.', 'B.Com', 'BCA'],
                'rating': 3.9,
                'facilities': ['Library', 'Computer Lab', 'Playground', 'Auditorium'],
                'established': 1980,
                'affiliation': 'University of Jammu'
            },
            {
                'id': '10',
                'name': 'Govt. College for Women M.A. Road',
                'district': 'Srinagar',
                'type': 'Government',
                'courses': ['B.A.', 'B.Sc.', 'B.Com', 'BBA', 'Home Science'],
                'rating': 4.4,
                'facilities': ['Girls Hostel', 'Wi-Fi', 'Library', 'Smart Classrooms', 'Cafeteria'],
                'website': 'http://www.gcwmaroad.edu.in/',
                'established': 1950,
                'affiliation': 'University of Kashmir'
            }
        ]
    
    def get_colleges(
        self,
        district: Optional[str] = None,
        course: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Get filtered list of colleges
        
        Args:
            district: Filter by district
            course: Filter by course
            search: Search in college name or courses
        
        Returns:
            List of college dictionaries
        """
        filtered = self.colleges.copy()
        
        # Filter by district
        if district:
            filtered = [c for c in filtered if c['district'].lower() == district.lower()]
        
        # Filter by course
        if course:
            filtered = [
                c for c in filtered 
                if any(course.lower() in course_name.lower() for course_name in c['courses'])
            ]
        
        # Filter by search term
        if search:
            filtered = [
                c for c in filtered
                if (search in c['name'].lower() or
                    any(search in course.lower() for course in c['courses']))
            ]
        
        logger.info(f"Filtered colleges: {len(filtered)} results")
        return filtered
    
    def get_college_by_id(self, college_id: str) -> Optional[Dict[str, Any]]:
        """
        Get college by ID
        
        Args:
            college_id: College ID
        
        Returns:
            College dictionary or None if not found
        """
        for college in self.colleges:
            if college['id'] == college_id:
                return college
        return None
    
    def get_districts(self) -> List[str]:
        """Get list of all unique districts"""
        districts = set(c['district'] for c in self.colleges)
        return sorted(list(districts))
    
    def get_courses(self) -> List[str]:
        """Get list of all unique courses"""
        courses = set()
        for college in self.colleges:
            courses.update(college['courses'])
        return sorted(list(courses))
    
    def search_colleges(self, query: str) -> List[Dict[str, Any]]:
        """
        Search colleges by name, courses, or facilities
        
        Args:
            query: Search query
        
        Returns:
            List of matching colleges
        """
        query = query.lower()
        results = []
        
        for college in self.colleges:
            # Search in name
            if query in college['name'].lower():
                results.append(college)
                continue
            
            # Search in courses
            if any(query in course.lower() for course in college['courses']):
                results.append(college)
                continue
            
            # Search in facilities
            if any(query in facility.lower() for facility in college['facilities']):
                results.append(college)
                continue
        
        return results


