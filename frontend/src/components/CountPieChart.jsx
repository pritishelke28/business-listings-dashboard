import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, Legend } from 'recharts'

const COLORS = ['#e8a04c', '#5fb3a3', '#d9705f', '#7d8fce', '#c9c15f']

export default function CountPieChart({ data, height = 260 }) {
  if (!data || data.length === 0) return null

  return (
    <ResponsiveContainer width="100%" height={height}>
      <PieChart>
        <Pie
          data={data}
          dataKey="count"
          nameKey="label"
          innerRadius={55}
          outerRadius={90}
          paddingAngle={2}
        >
          {data.map((_, i) => (
            <Cell key={i} fill={COLORS[i % COLORS.length]} stroke="#1b212b" strokeWidth={2} />
          ))}
        </Pie>
        <Tooltip
          contentStyle={{ background: '#212836', border: '1px solid #2c3444', fontFamily: 'IBM Plex Mono', fontSize: 12 }}
          labelStyle={{ color: '#eef0e9' }}
        />
        <Legend
          formatter={(value) => <span style={{ color: '#a7ada3', fontFamily: 'IBM Plex Mono', fontSize: 12 }}>{value}</span>}
        />
      </PieChart>
    </ResponsiveContainer>
  )
}
