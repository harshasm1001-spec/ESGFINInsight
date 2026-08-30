import DashboardLayout from "../../layouts/DashboardLayout";

import KPICard from "../../components/KPICard";

import ChartCard from "../../components/ChartCard";





function AnalystDashboard(){



return(


<DashboardLayout>





<h1>

Analyst Dashboard

</h1>



<p>

Review ESG and Financial Assessments

</p>









<div className="kpi-grid">





<KPICard

title="Assigned Companies"

value="0"

description="Companies assigned for review"

icon="🏭"

/>







<KPICard

title="Pending ESG Reviews"

value="0"

description="ESG verification tasks"

icon="🌱"

/>







<KPICard

title="Pending Financial Reviews"

value="0"

description="Financial verification tasks"

icon="💰"

/>







<KPICard

title="Completed Reviews"

value="0"

description="Completed assessments"

icon="✅"

/>







</div>









<ChartCard title="Assigned Companies">



<table className="data-table">


<thead>

<tr>


<th>
Company
</th>


<th>
Assessment Type
</th>


<th>
Status
</th>


<th>
Action
</th>


</tr>


</thead>





<tbody>


<tr>


<td colSpan="4">


No assigned companies yet


</td>


</tr>


</tbody>


</table>





</ChartCard>









<ChartCard title="ESG Verification">



<p>

Review environmental, social and governance evidence submitted by companies.

</p>


</ChartCard>









<ChartCard title="Financial Verification">



<p>

Verify financial compliance calculations and supporting documents.

</p>


</ChartCard>









<ChartCard title="Reports">



<p>

Download completed assessment reports.

</p>


</ChartCard>









</DashboardLayout>


);


}



export default AnalystDashboard;