import React, { useState } from 'react';
import { Search, MapPin, BookOpen, ExternalLink, School } from 'lucide-react';
import { College } from '../types';

// Mock Data for J&K Government Colleges (Representative)
const MOCK_COLLEGES: College[] = [
  {
    id: '1',
    name: 'Govt. Gandhi Memorial Science College',
    district: 'Jammu',
    type: 'Government',
    courses: ['B.Sc. Medical', 'B.Sc. Non-Medical', 'BCA', 'M.Sc.'],
    rating: 4.5,
    facilities: ['Library', 'Labs', 'Hostel', 'Sports Complex'],
    website: 'http://www.ggmsciencecollege.in/'
  },
  {
    id: '2',
    name: 'Govt. College for Women, Parade Ground',
    district: 'Jammu',
    type: 'Government',
    courses: ['B.A.', 'B.Sc.', 'B.Com', 'Home Science'],
    rating: 4.3,
    facilities: ['Wi-Fi', 'Auditorium', 'Girls Hostel'],
  },
  {
    id: '3',
    name: 'Amar Singh College',
    district: 'Srinagar',
    type: 'Government',
    courses: ['B.A.', 'B.Sc.', 'B.Com', 'Mass Communication'],
    rating: 4.4,
    facilities: ['Heritage Building', 'Smart Classrooms', 'Library'],
  },
  {
    id: '4',
    name: 'Govt. Degree College, Baramulla',
    district: 'Baramulla',
    type: 'Government',
    courses: ['B.A.', 'B.Sc.', 'BCA', 'BBA', 'Mass Media'],
    rating: 4.2,
    facilities: ['Hostel', 'Computer Lab', 'Gym'],
  },
  {
    id: '5',
    name: 'Govt. Degree College, Kathua',
    district: 'Kathua',
    type: 'Government',
    courses: ['B.Sc.', 'B.A.', 'B.Com', 'BBA'],
    rating: 4.0,
    facilities: ['Playground', 'Library'],
  }
];

export const Colleges: React.FC = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [filterDistrict, setFilterDistrict] = useState('All');

  const filteredColleges = MOCK_COLLEGES.filter(college => {
    const matchesSearch = college.name.toLowerCase().includes(searchTerm.toLowerCase()) || 
                          college.courses.some(c => c.toLowerCase().includes(searchTerm.toLowerCase()));
    const matchesDistrict = filterDistrict === 'All' || college.district === filterDistrict;
    return matchesSearch && matchesDistrict;
  });

  const districts = ['All', ...Array.from(new Set(MOCK_COLLEGES.map(c => c.district)))];

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-slate-900">Government College Directory</h1>
        <p className="text-slate-600 mt-2">Find affordable, quality education near you.</p>
      </div>

      {/* Filters */}
      <div className="bg-white p-4 rounded-lg shadow-sm border border-slate-200 mb-6 flex flex-col md:flex-row gap-4">
        <div className="relative flex-grow">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-slate-400 h-5 w-5" />
          <input
            type="text"
            placeholder="Search by college name or course..."
            className="w-full pl-10 pr-4 py-2 border border-slate-300 rounded-md focus:ring-brand-500 focus:border-brand-500"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
        <select
          className="md:w-64 px-4 py-2 border border-slate-300 rounded-md focus:ring-brand-500 focus:border-brand-500 bg-white"
          value={filterDistrict}
          onChange={(e) => setFilterDistrict(e.target.value)}
        >
          {districts.map(d => (
            <option key={d} value={d}>{d === 'All' ? 'All Districts' : d}</option>
          ))}
        </select>
      </div>

      {/* Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filteredColleges.map((college) => (
          <div key={college.id} className="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden hover:shadow-md transition-all hover:-translate-y-1">
            <div className="p-5">
              <div className="flex justify-between items-start mb-2">
                <div className="bg-blue-50 p-2 rounded-lg">
                  <School className="text-brand-600 h-6 w-6" />
                </div>
                {college.rating && (
                  <span className="bg-yellow-100 text-yellow-800 text-xs font-bold px-2 py-1 rounded-full flex items-center">
                    ★ {college.rating}
                  </span>
                )}
              </div>
              <h3 className="text-lg font-bold text-slate-900 mb-1">{college.name}</h3>
              <div className="flex items-center text-slate-500 text-sm mb-4">
                <MapPin className="h-4 w-4 mr-1" />
                {college.district}
              </div>
              
              <div className="space-y-3">
                <div>
                  <h4 className="text-xs font-semibold text-slate-400 uppercase">Top Courses</h4>
                  <div className="flex flex-wrap gap-1 mt-1">
                    {college.courses.slice(0, 3).map((c, i) => (
                      <span key={i} className="bg-slate-100 text-slate-700 text-xs px-2 py-1 rounded">{c}</span>
                    ))}
                    {college.courses.length > 3 && <span className="text-xs text-slate-400 py-1 pl-1">+{college.courses.length - 3} more</span>}
                  </div>
                </div>

                <div>
                  <h4 className="text-xs font-semibold text-slate-400 uppercase">Facilities</h4>
                  <div className="flex flex-wrap gap-2 mt-1 text-sm text-slate-600">
                    {college.facilities.slice(0, 3).join(' • ')}
                  </div>
                </div>
              </div>

              <div className="mt-6 pt-4 border-t border-slate-100 flex justify-between items-center">
                 <span className="text-xs text-green-600 font-medium bg-green-50 px-2 py-1 rounded">Admissions Open</span>
                 {college.website && (
                    <a href={college.website} target="_blank" rel="noopener noreferrer" className="text-brand-600 hover:text-brand-800 text-sm font-medium flex items-center">
                      Visit Website <ExternalLink className="h-3 w-3 ml-1" />
                    </a>
                 )}
              </div>
            </div>
          </div>
        ))}
      </div>

      {filteredColleges.length === 0 && (
        <div className="text-center py-12">
          <p className="text-slate-500 text-lg">No colleges found matching your criteria.</p>
        </div>
      )}
    </div>
  );
};
