import api from "./api";




// =====================================
// VIEWER DASHBOARD
// =====================================



// Get viewer dashboard summary

export const getViewerDashboard = async()=>{


    const response = await api.get(

        "/viewer/"

    );


    return response.data;


};









// =====================================
// RANKING
// =====================================



// Get company rankings

export const getRankings = async()=>{


    const response = await api.get(

        "/ranking/"

    );


    return response.data;


};









// Get specific company rank

export const getCompanyRanking = async(companyId)=>{


    const response = await api.get(

        `/ranking/${companyId}`

    );


    return response.data;


};









// =====================================
// COMPANY COMPARISON
// =====================================



// Compare companies

export const compareCompanies = async(companyIds)=>{


    const response = await api.post(

        "/viewer/compare",

        {

            company_ids:companyIds

        }

    );


    return response.data;


};









// Search company

export const searchCompany = async(keyword)=>{


    const response = await api.get(

        `/viewer/search/${keyword}`

    );


    return response.data;


};









// =====================================
// REPORTS
// =====================================



// Get viewer reports

export const getViewerReports = async()=>{


    const response = await api.get(

        "/reports/"

    );


    return response.data;


};
// =====================================
// ESGFIN COMPANY PERFORMANCE
// =====================================


// Get selected company ESGFIN performance

export const getCompanyPerformance = async(companyId)=>{


    const response = await api.get(

        `/viewer/performance/${companyId}`

    );


    return response.data;


};