import DashboardLayout from "../../layouts/DashboardLayout";

import KPICard from "../../components/KPICard";

import ChartCard from "../../components/ChartCard";

import { NavLink } from "react-router-dom";





function AdminDashboard(){



return(


<DashboardLayout>





<h1>

Admin Dashboard

</h1>



<p>

Manage companies, documents and ESGFIN assessment workflow

</p>









<div className="kpi-grid">





<KPICard

title="Registered Companies"

value="1"

description="Manufacturing companies"

icon="🏢"

/>






<KPICard

title="Uploaded Documents"

value="3"

description="BRSR and Financial documents"

icon="📄"

/>






<KPICard

title="ESG Assessments"

value="1"

description="ESG analysis completed"

icon="🌱"

/>






<KPICard

title="Financial Assessments"

value="1"

description="Financial analysis completed"

icon="💰"

/>





</div>









<ChartCard title="Admin Modules">





<div className="score-grid">







<NavLink

to="/admin/companies"

className="score-card"

>


<h3>

🏢 Company Management

</h3>


<p>

Create and manage companies

</p>


</NavLink>









<NavLink

to="/admin/upload"

className="score-card"

>


<h3>

📤 Document Upload

</h3>


<p>

Upload BRSR and financial documents

</p>


</NavLink>









<NavLink

to="/admin/esg"

className="score-card"

>


<h3>

🌱 ESG Management

</h3>


<p>

Monitor ESG assessments

</p>


</NavLink>









<NavLink

to="/admin/financial"

className="score-card"

>


<h3>

💰 Financial Management

</h3>


<p>

Manage financial compliance analysis

</p>


</NavLink>









<NavLink

to="/admin/integrated"

className="score-card"

>


<h3>

⭐ Integrated ESGFIN

</h3>


<p>

View final ESGFIN assessment

</p>


</NavLink>







</div>





</ChartCard>









<ChartCard title="Admin Workflow">



<ol>


<li>

Create company profile

</li>


<li>

Upload BRSR and financial documents

</li>


<li>

Start ESG assessment

</li>


<li>

Generate financial compliance score

</li>


<li>

Generate integrated ESGFIN score

</li>


</ol>



</ChartCard>









</DashboardLayout>


);


}



export default AdminDashboard;