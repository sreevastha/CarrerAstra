import React from 'react';
import { Calendar, Bell, ChevronRight } from 'lucide-react';
import { TimelineEvent } from '../types';

const EVENTS: TimelineEvent[] = [
  { id: '1', title: 'CUET UG Registration', date: 'Feb 15 - Mar 30, 2025', type: 'Exam', description: 'Mandatory entrance test for Central Universities.' },
  { id: '2', title: 'JKCET Application', date: 'Mar 10 - Apr 15, 2025', type: 'Exam', description: 'State level engineering entrance exam.' },
  { id: '3', title: 'Govt College Admissions', date: 'June 01, 2025', type: 'Admission', description: 'Admissions open for B.A., B.Sc., B.Com across J&K colleges.' },
  { id: '4', title: 'Post-Matric Scholarship', date: 'July 15, 2025', type: 'Scholarship', description: 'Financial aid for eligible minority students.' },
];

export const Timeline: React.FC = () => {
  return (
    <div className="max-w-4xl mx-auto px-4 py-8">
       <div className="mb-8">
        <h1 className="text-3xl font-bold text-slate-900">Important Dates</h1>
        <p className="text-slate-600 mt-2">Never miss a deadline. Track exams, admissions, and scholarships.</p>
      </div>

      <div className="relative border-l-4 border-brand-200 ml-4 space-y-8">
        {EVENTS.map((event) => (
          <div key={event.id} className="relative pl-8">
            {/* Dot */}
            <div className={`absolute -left-[13px] top-2 h-6 w-6 rounded-full border-4 border-white shadow-sm flex items-center justify-center
              ${event.type === 'Exam' ? 'bg-red-500' : event.type === 'Admission' ? 'bg-green-500' : 'bg-yellow-500'}`}>
            </div>
            
            <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200 hover:shadow-md transition-shadow">
              <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-2">
                <span className={`inline-block px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wide w-fit mb-2 sm:mb-0
                  ${event.type === 'Exam' ? 'bg-red-100 text-red-800' : event.type === 'Admission' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'}`}>
                  {event.type}
                </span>
                <span className="flex items-center text-slate-500 font-medium text-sm">
                  <Calendar className="h-4 w-4 mr-2" />
                  {event.date}
                </span>
              </div>
              
              <h3 className="text-xl font-bold text-slate-900 mb-2">{event.title}</h3>
              <p className="text-slate-600">{event.description}</p>
              
              <div className="mt-4 pt-4 border-t border-slate-100 flex justify-end">
                <button className="flex items-center text-sm font-medium text-brand-600 hover:text-brand-800">
                  <Bell className="h-4 w-4 mr-1" />
                  Set Reminder
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
