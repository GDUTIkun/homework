function drop = airgap_drop(eg, f, speed, parameters)
% Estimate stator current from the two branches connected at E_g.
% All electrical quantities are per unit, and egABC is PWM-scaled.
eg = eg(:);
frequencyPu = f / parameters(6);
if frequencyPu <= 0
    drop = zeros(3,1);
    return
end
slip = 1 - speed / frequencyPu;
rs = parameters(1);
rr = parameters(3);
xls = frequencyPu * parameters(2);
xlr = frequencyPu * parameters(4);
xm = frequencyPu * parameters(5);
rotorAdmittance = slip / complex(rr,slip * xlr);
magnetizingAdmittance = 1 / complex(0,xm);
statorDropRatio = complex(rs,xls) * (rotorAdmittance + magnetizingAdmittance);
% Transform the phasor voltage drop to instantaneous ABC signals.
quadrature = [eg(3)-eg(2); eg(1)-eg(3); eg(2)-eg(1)] / sqrt(3);
drop = real(statorDropRatio) * eg + imag(statorDropRatio) * quadrature;
end