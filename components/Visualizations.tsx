import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, Legend, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar } from 'recharts';
import { CareerRecommendation } from '../types';

// --- D3 Component: Force Directed Graph for Course -> Job Mapping ---

interface Node extends d3.SimulationNodeDatum {
  id: string;
  group: number;
}

interface Link extends d3.SimulationLinkDatum<Node> {
  source: string | Node;
  target: string | Node;
  value: number;
}

interface CareerNetworkProps {
  careerName: string;
  degrees: string[];
  jobs: string[];
}

export const CareerNetworkGraph: React.FC<CareerNetworkProps> = ({ careerName, degrees, jobs }) => {
  const svgRef = useRef<SVGSVGElement>(null);

  useEffect(() => {
    if (!svgRef.current) return;

    const width = 600;
    const height = 400;

    // Clear previous render
    d3.select(svgRef.current).selectAll("*").remove();

    const svg = d3.select(svgRef.current)
      .attr("viewBox", [0, 0, width, height])
      .attr("class", "w-full h-full bg-slate-50 rounded-lg border border-slate-200");

    // Prepare Data
    // Group 1: Career Center, Group 2: Degrees, Group 3: Jobs
    const nodes: Node[] = [
      { id: careerName, group: 1 },
      ...degrees.map(d => ({ id: d, group: 2 })),
      ...jobs.map(j => ({ id: j, group: 3 }))
    ];

    const links: Link[] = [
      ...degrees.map(d => ({ source: careerName, target: d, value: 2 })),
      ...degrees.flatMap(d => jobs.map(j => ({ source: d, target: j, value: 1 }))) // Simplify: Connect all degrees to all jobs for this demo, in reality logic differs
    ];

    const simulation = d3.forceSimulation(nodes)
      .force("link", d3.forceLink(links).id((d: any) => d.id).distance(100))
      .force("charge", d3.forceManyBody().strength(-300))
      .force("center", d3.forceCenter(width / 2, height / 2));

    const link = svg.append("g")
      .attr("stroke", "#999")
      .attr("stroke-opacity", 0.6)
      .selectAll("line")
      .data(links)
      .join("line")
      .attr("stroke-width", (d) => Math.sqrt(d.value));

    const node = svg.append("g")
      .attr("stroke", "#fff")
      .attr("stroke-width", 1.5)
      .selectAll("circle")
      .data(nodes)
      .join("circle")
      .attr("r", (d) => d.group === 1 ? 20 : (d.group === 2 ? 12 : 8))
      .attr("fill", (d) => d.group === 1 ? "#0ea5e9" : (d.group === 2 ? "#f97316" : "#10b981"))
      .call(drag(simulation) as any);

    node.append("title")
      .text(d => d.id);

    const labels = svg.append("g")
      .selectAll("text")
      .data(nodes)
      .join("text")
      .attr("dx", 15)
      .attr("dy", 4)
      .text(d => d.id)
      .attr("font-size", "10px")
      .attr("fill", "#333");

    simulation.on("tick", () => {
      link
        .attr("x1", (d: any) => d.source.x)
        .attr("y1", (d: any) => d.source.y)
        .attr("x2", (d: any) => d.target.x)
        .attr("y2", (d: any) => d.target.y);

      node
        .attr("cx", (d: any) => d.x)
        .attr("cy", (d: any) => d.y);
      
      labels
        .attr("x", (d: any) => d.x)
        .attr("y", (d: any) => d.y);
    });

    function drag(simulation: d3.Simulation<Node, undefined>) {
      function dragstarted(event: any) {
        if (!event.active) simulation.alphaTarget(0.3).restart();
        event.subject.fx = event.subject.x;
        event.subject.fy = event.subject.y;
      }
      
      function dragged(event: any) {
        event.subject.fx = event.x;
        event.subject.fy = event.y;
      }
      
      function dragended(event: any) {
        if (!event.active) simulation.alphaTarget(0);
        event.subject.fx = null;
        event.subject.fy = null;
      }
      
      return d3.drag()
        .on("start", dragstarted)
        .on("drag", dragged)
        .on("end", dragended);
    }

  }, [careerName, degrees, jobs]);

  return <svg ref={svgRef} className="w-full h-[400px]"></svg>;
};

// --- Recharts Components ---

interface MatchChartProps {
  recommendations: CareerRecommendation[];
}

export const MatchScoreChart: React.FC<MatchChartProps> = ({ recommendations }) => {
  const data = recommendations.map(rec => ({
    subject: rec.title.split(' ')[0], // Shorten name
    A: rec.matchScore,
    fullMark: 100,
  }));

  return (
    <div className="w-full" style={{ height: '256px' }}>
      <ResponsiveContainer width="100%" height={256}>
        <RadarChart cx="50%" cy="50%" outerRadius="80%" data={data}>
          <PolarGrid />
          <PolarAngleAxis dataKey="subject" />
          <PolarRadiusAxis angle={30} domain={[0, 100]} />
          <Radar name="Match Score" dataKey="A" stroke="#0ea5e9" fill="#0ea5e9" fillOpacity={0.6} />
          <Tooltip />
        </RadarChart>
      </ResponsiveContainer>
    </div>
  );
};

export const SalaryTrendChart = () => {
    // Mock data illustrating the value of graduation vs just grade 12
    const data = [
        { year: 'Year 1', graduate: 3.5, nonGraduate: 2.5 },
        { year: 'Year 3', graduate: 4.8, nonGraduate: 3.0 },
        { year: 'Year 5', graduate: 7.2, nonGraduate: 3.5 },
        { year: 'Year 10', graduate: 12.5, nonGraduate: 4.5 },
    ];

    return (
        <div className="w-full bg-white p-4 rounded-xl shadow-sm" style={{ height: '288px' }}>
            <h4 className="text-center font-semibold mb-4 text-slate-700">Projected Income Growth (LPA)</h4>
            <ResponsiveContainer width="100%" height={240}>
                <BarChart
                    data={data}
                    margin={{ top: 5, right: 30, left: 20, bottom: 5 }}
                >
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="year" />
                    <YAxis label={{ value: 'Lakhs Per Annum', angle: -90, position: 'insideLeft' }} />
                    <Tooltip />
                    <Legend />
                    <Bar dataKey="nonGraduate" name="Grade 12 Level Jobs" fill="#94a3b8" />
                    <Bar dataKey="graduate" name="After Graduation" fill="#0ea5e9" />
                </BarChart>
            </ResponsiveContainer>
        </div>
    );
};
