import api from "./api";




// =====================================
// COMPANY DASHBOARD
// =====================================



// Get Company Dashboard

export const getCompanyDashboard = async(companyId)=>{


    const response = await api.get(

        `/company/dashboard/${companyId}`

    );


    return response.data;


};









// =====================================
// COMPANY SCORES
// =====================================



// Get ESGFIN Assessment Result

export const getCompanyAssessment = async(companyId)=>{


    const response = await api.get(

        `/company/dashboard/${companyId}`

    );


    return response.data;


};









// =====================================
// CHANGE REQUEST WORKFLOW
// =====================================



// Submit change request

export const createChangeRequest = async(

    data

)=>{


    const response = await api.post(

        "/company/request-change",

        data

    );


    return response.data;


};









// Get company requests

export const getChangeRequests = async(companyId)=>{


    const response = await api.get(

        `/company/${companyId}/requests`

    );


    return response.data;


};









// =====================================
// COMPANY REPORTS
// =====================================



// Get Company Report

export const getCompanyReport = async(companyId)=>{


    const response = await api.get(

        `/company/report/${companyId}`

    );


    return response.data;


};









// =====================================
// AI GAP + RECOMMENDATION
// =====================================



// Get AI Gap Analysis

export const getCompanyGapAnalysis = async(companyId)=>{


    const response = await api.get(

        `/integrated-gap/${companyId}`

    );


    return response.data;


};








// Get AI Recommendations

export const getCompanyRecommendations = async(companyId)=>{


    const response = await api.get(

        `/strategic-recommendation/${companyId}`

    );


    return response.data;


};